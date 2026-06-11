from typing import List, Dict, Optional, Union, Any

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import SQLAlchemyError
from pydantic import BaseModel, Field
from datetime import datetime, timezone
from urllib.parse import quote
from contextlib import contextmanager
from functools import wraps
import pandas as pd
import numpy as np

from backend.entity.base.Log import log
from backend.settings import sg_mysql_settings

# 自定义响应模型
class DatabaseResponse(BaseModel):
    """
    数据库操作专用响应模型

    Attributes:
        success (bool): 操作是否成功
        timestamp (datetime): 响应时间戳(UTC时区)
        data (Optional[Union[dict, list]]): 成功时返回的数据负载
        error (Optional[dict]): 失败时的错误详情
    """
    success: bool
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    data: Optional[Union[dict, list]] = None
    error: Optional[dict] = None

    @classmethod
    def success_response(
            cls,
            data
    ) -> "DatabaseResponse":
        """构建成功响应"""
        return cls(
            success=True,
            timestamp=datetime.now(timezone.utc),
            data=data,
            error=None
        )

    @classmethod
    def failure_response(
            cls,
            error_code: str,
            user_message: str,
            debug_details: Optional[str] = None
    ) -> "DatabaseResponse":
        """构建失败响应"""
        return cls(
            success=False,
            timestamp=datetime.now(timezone.utc),
            data=None,
            error={
                "code": error_code,
                "message": user_message,
                "details": debug_details
            }
        )


class DatabaseManager:
    def __init__(self, settings, pool_size=20, max_overflow=30, pool_timeout=30):
        self.engine = create_engine(
            self._load_db_url(settings),
            pool_size=pool_size,
            max_overflow=max_overflow,
            pool_timeout=pool_timeout,
            pool_recycle=1800,
            pool_pre_ping=True,
        )
        self.session_factory = sessionmaker(bind=self.engine)

    # region 核心事务方法
    @contextmanager
    def transaction(self):
        """事务上下文管理器"""
        session = self.session_factory()
        try:
            session.begin()
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def transactional(self, func):
        """实例方法装饰器"""

        @wraps(func)
        def wrapper(*args, **kwargs):
            with self.transaction() as session:
                return func(*args, **kwargs, session=session)

        return wrapper

    # endregion

    # region 数据库操作方法
    def execute_query(
            self,
            sql: str,
            params: Optional[Dict[str, Any]] = None,
            timeout: Optional[int] = 30,
            session=None
    ) -> DatabaseResponse | None:
        local_session = session if session else self.session_factory()
        try:
            result = local_session.execute(
                text(sql),
                params or {},
                execution_options={"timeout": timeout} if timeout else None
            )
            return DatabaseResponse.success_response(
                [dict(row._mapping) for row in result]
            )
        except SQLAlchemyError as e:
            log.error_log(f"Query failed: {str(e)}")
            return DatabaseResponse.failure_response(
                "DB_QUERY_ERROR", "Query failed", str(e)
            )
        finally:
            if not session:
                local_session.close()

    def execute_update(
            self,
            sql: str,
            params: Optional[Union[Dict[str, Any], List[Dict[str, Any]]]] = None,
            batch_size: Optional[int] = None,
            session=None
    ) -> DatabaseResponse | None:

        local_session = session if session else self.session_factory()

        try:
            if isinstance(params, list):
                return self._batch_execute(session, sql, params, batch_size)

            result = local_session.execute(text(sql), params or {})
            # 如果没有session传进来则主动自己提交事务
            if not session:
                local_session.commit()
            return DatabaseResponse.success_response(
                {"affected_rows": result.rowcount}
            )
        except SQLAlchemyError as e:
            log.error_log(f"Update failed: {str(e)}")
            if not session:
                local_session.rollback()
            return DatabaseResponse.failure_response(
                "DB_UPDATE_ERROR", "Update failed", str(e)
            )
        finally:
            if not session:
                local_session.close()

    def execute_insert(self, sql, params, timeout=30, session=None) -> DatabaseResponse | None:

        local_session = session if session else self.session_factory()
        try:
            # 修改点：移除自动拼接RETURNING子句
            result = local_session.execute(
                text(sql),  # 直接使用原始SQL
                params,
                execution_options={"timeout": timeout} if timeout else None
            )
            # 显式获取最后插入ID
            inserted_id = result.lastrowid or local_session.execute(text("SELECT LAST_INSERT_ID()")).scalar()
            # 如果没有session传进来则主动自己提交事务
            if not session:
                local_session.commit()

            return DatabaseResponse.success_response({"inserted_id": inserted_id})
        except SQLAlchemyError as e:
            if not session:
                local_session.rollback()
            log.error_log(f"Insert failed: {str(e)}")
            return DatabaseResponse.failure_response(
                "DB_INSERT_ERROR", "Insert failed", str(e)
            )
        finally:
            if not session:
                local_session.close()

    def execute_batch_insert(
            self,
            sql: str,
            params_list: List[Dict[str, Any]],
            batch_size: Optional[int] = 1000,
            timeout: Optional[int] = 60,
            session=None
    ) -> DatabaseResponse | None:
        """
        批量插入数据方法

        Args:
            sql (str): 插入SQL语句
            params_list (List[Dict[str, Any]]): 参数列表，每个字典对应一行数据
            batch_size (Optional[int]): 每批次处理的记录数，默认1000
            timeout (Optional[int]): 超时时间（秒），默认60
            session (Session, optional): 可选的会话对象，用于事务管理

        Returns:
            DatabaseResponse: 包含插入结果的响应对象
        """
        if not params_list:
            return DatabaseResponse.success_response({"inserted_count": 0})

        local_session = session if session else self.session_factory()
        
        try:
            total_inserted = 0
            batch_size = batch_size or len(params_list)
            
            for i in range(0, len(params_list), batch_size):
                batch = params_list[i:i + batch_size]
                
                # 使用executemany进行批量插入
                result = local_session.execute(
                    text(sql),
                    batch,
                    execution_options={"timeout": timeout} if timeout else None
                )
                total_inserted += result.rowcount
            
            # 如果没有session传进来则主动自己提交事务
            if not session:
                local_session.commit()
                
            return DatabaseResponse.success_response({
                "inserted_count": total_inserted,
                "batches_processed": (len(params_list) + batch_size - 1) // batch_size
            })
        except SQLAlchemyError as e:
            if not session:
                local_session.rollback()
            log.error_log(f"Batch insert failed: {str(e)}")
            return DatabaseResponse.failure_response(
                "DB_BATCH_INSERT_ERROR", "Batch insert failed", str(e)
            )
        finally:
            if not session:
                local_session.close()

    def execute_batch_delete(
            self,
            sql: str,
            params_list: List[Dict[str, Any]],
            batch_size: Optional[int] = 1000,
            timeout: Optional[int] = 60,
            session=None
    ) -> DatabaseResponse | None:
        """
        批量删除数据方法

        Args:
            sql (str): 删除SQL语句，通常包含WHERE条件
            params_list (List[Dict[str, Any]]): 参数列表，每个字典对应一个删除条件
            batch_size (Optional[int]): 每批次处理的记录数，默认1000
            timeout (Optional[int]): 超时时间（秒），默认60
            session (Session, optional): 可选的会话对象，用于事务管理

        Returns:
            DatabaseResponse: 包含删除结果的响应对象
        """
        if not params_list:
            return DatabaseResponse.success_response({"deleted_count": 0})

        local_session = session if session else self.session_factory()
        
        try:
            total_deleted = 0
            batch_size = batch_size or len(params_list)
            
            for i in range(0, len(params_list), batch_size):
                batch = params_list[i:i + batch_size]
                
                # 对每个条件执行删除操作
                for params in batch:
                    result = local_session.execute(
                        text(sql),
                        params,
                        execution_options={"timeout": timeout} if timeout else None
                    )
                    total_deleted += result.rowcount
            
            # 如果没有session传进来则主动自己提交事务
            if not session:
                local_session.commit()
                
            return DatabaseResponse.success_response({
                "deleted_count": total_deleted,
                "batches_processed": (len(params_list) + batch_size - 1) // batch_size
            })
        except SQLAlchemyError as e:
            if not session:
                local_session.rollback()
            log.error_log(f"Batch delete failed: {str(e)}")
            return DatabaseResponse.failure_response(
                "DB_BATCH_DELETE_ERROR", "Batch delete failed", str(e)
            )
        finally:
            if not session:
                local_session.close()

    def execute_batch_delete_by_ids(
            self,
            table_name: str,
            id_column: str,
            ids: List[Union[int, str]],
            batch_size: Optional[int] = 100,
            timeout: Optional[int] = 30,
            session=None
    ) -> DatabaseResponse | None:
        """
        通过ID列表批量删除数据

        Args:
            table_name (str): 表名
            id_column (str): ID列名
            ids (List[Union[int, str]]): 要删除的ID列表
            batch_size (Optional[int]): 每批次处理的ID数量，默认100
            timeout (Optional[int]): 超时时间（秒），默认30
            session (Session, optional): 可选的会话对象，用于事务管理

        Returns:
            DatabaseResponse: 包含删除结果的响应对象
        """
        if not ids:
            return DatabaseResponse.success_response({"deleted_count": 0})

        local_session = session if session else self.session_factory()
        
        try:
            total_deleted = 0
            batch_size = batch_size or len(ids)
            
            for i in range(0, len(ids), batch_size):
                batch_ids = ids[i:i + batch_size]
                
                # 构建IN条件的SQL语句
                placeholders = ", ".join(f":id_{j}" for j in range(len(batch_ids)))
                sql = f"DELETE FROM {table_name} WHERE {id_column} IN ({placeholders})"
                
                # 构建参数字典
                params = {f"id_{j}": batch_ids[j] for j in range(len(batch_ids))}
                
                # 执行删除
                result = local_session.execute(
                    text(sql),
                    params,
                    execution_options={"timeout": timeout} if timeout else None
                )
                total_deleted += result.rowcount
            
            # 如果没有session传进来则主动自己提交事务
            if not session:
                local_session.commit()
                
            return DatabaseResponse.success_response({
                "deleted_count": total_deleted,
                "batches_processed": (len(ids) + batch_size - 1) // batch_size
            })
        except SQLAlchemyError as e:
            if not session:
                local_session.rollback()
            log.error_log(f"Batch delete by IDs failed: {str(e)}")
            return DatabaseResponse.failure_response(
                "DB_BATCH_DELETE_BY_IDS_ERROR", "Batch delete by IDs failed", str(e)
            )
        finally:
            if not session:
                local_session.close()

    def execute_dataframe_insert(
            self,
            table_name: str,
            df: pd.DataFrame,
            batch_size: Optional[int] = 1000,
            timeout: Optional[int] = 60,
            session=None
    ) -> DatabaseResponse | None:
        """
        将DataFrame数据插入到数据库表中

        Args:
            table_name (str): 要插入的表名
            df (pandas.DataFrame): 包含要插入数据的DataFrame对象
            batch_size (Optional[int]): 每批次处理的记录数，默认1000
            timeout (Optional[int]): 超时时间（秒），默认60
            session (Session, optional): 可选的会话对象，用于事务管理

        Returns:
            DatabaseResponse: 包含插入结果的响应对象
        """
        try:
            # 检查DataFrame是否为空
            if df.empty:
                return DatabaseResponse.success_response({"inserted_count": 0})
            
            # 处理空值 - 这里添加更全面的空值处理
            df_copy = df.copy()
            # 处理各种类型的空值
            # 将所有的NaN, None, 以及pandas的NA值替换为None (Python的None会被SQLAlchemy正确转换为SQL NULL)
            for col in df_copy.columns:
                df_copy[col] = df_copy[col].map(lambda x: None if (pd.isna(x) or x is None) else x)
            
            # 将DataFrame转换为字典列表
            records = df_copy.to_dict(orient='records')
            
            # 构建插入SQL语句
            columns = df_copy.columns.tolist()
            placeholders = ', '.join([f":{col}" for col in columns])
            sql = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})"
            
            # 调用批量插入方法
            return self.execute_batch_insert(
                sql=sql,
                params_list=records,
                batch_size=batch_size,
                timeout=timeout,
                session=session
            )
        
        except Exception as e:
            log.error_log(f"DataFrame insert failed: {str(e)}")
            return DatabaseResponse.failure_response(
                "DB_DATAFRAME_INSERT_ERROR", "DataFrame insert failed", str(e)
            )

    # endregion

    # region 辅助方法
    @staticmethod
    def _load_db_url(settings):

        if settings.ca:
            return (
                    f"mysql+pymysql://{settings.user}:{quote(settings.password)}"
                    f"@{settings.host}:{settings.port}/{settings.dbname}"
                    "?ssl_verify_cert=True"  # 强制证书验证
                    "&ssl_ca=" + quote(str(settings.ca))  # 路径编码
            )

        return f"mysql+pymysql://{settings.user}:{quote(settings.password)}@{settings.host}:{settings.port}/{settings.dbname}"


    def _batch_execute(
            self,
            session: Session,
            sql: str,
            params_list: List[Dict[str, Any]],
            batch_size: Optional[int]
    ) -> DatabaseResponse:
        """批量操作分片处理"""
        total_rows = 0
        batch_size = batch_size or len(params_list)

        local_session = session if session else self.session_factory()

        try:
            for i in range(0, len(params_list), batch_size):
                batch = params_list[i:i + batch_size]
                result = local_session.execute(text(sql), batch)
                total_rows += result.rowcount

            if not session:
                local_session.commit()

            return DatabaseResponse.success_response(
                data={"affected_rows": total_rows}
            )

        except SQLAlchemyError as e:
            if not session:
                local_session.rollback()
            raise e
        finally:
            if not session:
                local_session.close()
    # endregion


# 使用示例
if __name__ == "__main__":
    # 初始化带连接池配置的实例
    manager = DatabaseManager(sg_mysql_settings)

    # 查询示例
    # query_res = manager.execute_query(
    #     "SELECT * FROM t_demo WHERE name = :name",
    #     {"name": 'demo'},
    #     timeout=10
    # )
    # print(query_res)

    # 批量更新示例
    # update_res = manager.execute_update(
    #     "INSERT INTO t_demo (name, description, create_time) VALUES (:name, :description, :create_time)",
    #     [
    #         {
    #             "name": f"Name {i}", "description": f"description {i}", "create_time": datetime.now()
    #         } for i in range(1000)
    #     ],
    #     batch_size=100
    # )
    # print(update_res)

    # 删除示例
    # delete_res = manager.execute_update(
    #     "DELETE FROM t_demo "
    # )
    # print(delete_res)

    # 插入新用户示例
    # insert_res = manager.execute_insert(
    #     """
    #     INSERT INTO t_demo (name, description)
    #     VALUES (:name, :description)
    #     """,
    #     {"name": "John", "description": "john@example.com"}
    # )
    #
    # if insert_res.success:
    #     user_id = insert_res.data
    #     print(f"New user ID: {user_id}")

    # 手动事务示例
    # try:
    #     with manager.session_factory() as session:
    #         # 在事务中执行多个操作
    #         session.execute(text("INSERT INTO t_demo (name, description) VALUES ('John4', 'john@example.com4')"))
    #         session.execute(text("INSERT INTO t_demo (name, description) VALUES ('Jane5', 'jane@example.com5')"))
    #         session.commit()
    # except SQLAlchemyError as e:
    #     session.rollback()
    #     print(f"An error occurred: {e}")

    # 自动事务示例
    # @manager.transactional
    # def create_user_order(session: Session):
    #     # 插入订单
    #     insert_order = manager.execute_insert(
    #         "INSERT INTO t_demo (name, description) VALUES (:name, :description)",
    #         {"name": "1", "description": "1"},
    #         session=session
    #     )
    #
    #     # 更新用户订单计数
    #     manager.execute_update(
    #         "UPDATE t_demo SET description = :description WHERE id = :name",
    #         {"description": "123456", "name": "1"},
    #         session=session
    #     )
    #
    #     return insert_order.data
    #
    #
    # create_user_order()

    # 批量插入示例
    # from datetime import datetime
    # 
    # # 准备批量插入的数据
    # batch_data = [
    #     {"kb_name": f"kb_{i}", "kb_type": "text", "status": 1, "create_time": datetime.now()}
    #     for i in range(1, 101)  # 插入100条记录
    # ]
    # 
    # # 调用批量插入方法
    # batch_insert_res = manager.execute_batch_insert(
    #     """
    #     INSERT INTO t_uc7_config (kb_name, kb_type, status, create_time) 
    #     VALUES (:kb_name, :kb_type, :status, :create_time)
    #     """,
    #     params_list=batch_data,
    #     batch_size=20  # 每批处理20条记录
    # )
    # 
    # if batch_insert_res.success:
    #     print(f"批量插入成功，共插入{batch_insert_res.data['inserted_count']}条记录")
    #     print(f"共处理{batch_insert_res.data['batches_processed']}个批次")
    # else:
    #     print(f"批量插入失败: {batch_insert_res.error['message']}")
    #     print(f"错误详情: {batch_insert_res.error['details']}")

    # 批量删除示例
    # # 准备批量删除的条件
    # batch_delete_conditions = [
    #     {"kb_name": f"kb_{i}"} 
    #     for i in range(1, 51)  # 删除kb_1到kb_50
    # ]
    # 
    # # 调用批量删除方法
    # batch_delete_res = manager.execute_batch_delete(
    #     """
    #     DELETE FROM t_uc7_config 
    #     WHERE kb_name = :kb_name
    #     """,
    #     params_list=batch_delete_conditions,
    #     batch_size=10  # 每批处理10条记录
    # )
    # 
    # if batch_delete_res.success:
    #     print(f"批量删除成功，共删除{batch_delete_res.data['deleted_count']}条记录")
    #     print(f"共处理{batch_delete_res.data['batches_processed']}个批次")
    # else:
    #     print(f"批量删除失败: {batch_delete_res.error['message']}")
    #     print(f"错误详情: {batch_delete_res.error['details']}")

    # 通过ID批量删除示例
    # # 准备要删除的ID列表
    # ids_to_delete = [1, 2, 3, 4, 5, 10, 15, 20, 25, 30]
    # 
    # # 调用通过ID批量删除方法
    # batch_delete_by_ids_res = manager.execute_batch_delete_by_ids(
    #     table_name="t_uc7_config",
    #     id_column="id",
    #     ids=ids_to_delete,
    #     batch_size=5  # 每批处理5个ID
    # )
    # 
    # if batch_delete_by_ids_res.success:
    #     print(f"通过ID批量删除成功，共删除{batch_delete_by_ids_res.data['deleted_count']}条记录")
    #     print(f"共处理{batch_delete_by_ids_res.data['batches_processed']}个批次")
    # else:
    #     print(f"通过ID批量删除失败: {batch_delete_by_ids_res.error['message']}")
    #     print(f"错误详情: {batch_delete_by_ids_res.error['details']}")

    # DataFrame插入示例
    # import pandas as pd
    # from datetime import datetime
    # 
    # # 创建示例DataFrame
    # data = {
    #     'kb_name': [f'dataframe_kb_{i}' for i in range(1, 6)],
    #     'kb_type': ['text', 'image', 'audio', 'video', 'text'],
    #     'status': [1, 1, 0, 1, 0],
    #     'create_time': [datetime.now() for _ in range(5)]
    # }
    # df = pd.DataFrame(data)
    # 
    # # 调用DataFrame插入方法
    # df_insert_res = manager.execute_dataframe_insert(
    #     table_name='t_uc7_config',
    #     df=df,
    #     batch_size=2  # 每批处理2条记录
    # )
    # 
    # if df_insert_res.success:
    #     print(f"DataFrame插入成功，共插入{df_insert_res.data['inserted_count']}条记录")
    #     print(f"共处理{df_insert_res.data['batches_processed']}个批次")
    # else:
    #     print(f"DataFrame插入失败: {df_insert_res.error['message']}")
    #     print(f"错误详情: {df_insert_res.error['details']}")
