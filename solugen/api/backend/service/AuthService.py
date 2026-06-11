from backend.vo.auth import ReqVo
from backend.service.BaseService import BaseService
from backend.common.cost_time_decorator import cost_time_without_pre_log
from backend.entity.base.Log import log
import bcrypt
import threading


class AuthService(BaseService):
    def __init__(self, db_managers):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]
        self._user_locks = {}
        self._locks_lock = threading.Lock()
        self._sso_login_cache = {}

    @cost_time_without_pre_log
    def login(self, req: ReqVo.AuthLogin):
        try:
            import time
            current_time = time.time()
            
            user_lock = self._get_user_lock(req.username)
            with user_lock:
                # 防重复登录检查
                last_login_time = self._sso_login_cache.get(f"login_{req.username}", 0)
                if current_time - last_login_time < 2:
                    log.warning(f"[login] Duplicate login detected for user {req.username}, ignoring")
                    sql = """
                    SELECT eid, id, email, status, user_name, solu_group
                    FROM t_sys_user
                    WHERE eid = :username
                    """
                    res = self.primary_db_manager.execute_query(sql, {"username": req.username})
                    return res.data[0] if res.success and res.data else None
                
                self._sso_login_cache[f"login_{req.username}"] = current_time
                
                sql = """
                SELECT eid, id, email, status, user_name, solu_group, password
                FROM t_sys_user
                WHERE eid = :username
                """
                res = self.primary_db_manager.execute_query(
                    sql,
                    {"username": req.username}
                )

                if not res.success:
                    log.error(f"[login] Database query failed: {res.error['message']}")
                    raise Exception(f"Database query failed: {res.error['message']}")

                if not res.data:
                    log.error(f"[login] Login failed: User not found")
                    raise Exception("Login failed: User not found or invalid credentials")

                user_data = res.data[0]
                stored_hash = user_data['password'].encode('utf-8')
                input_password = req.password.encode('utf-8')

                if not bcrypt.checkpw(input_password, stored_hash):
                    log.error(f"[login] Login failed: Invalid password for user {req.username}")
                    raise Exception("Login failed: User not found or invalid credentials")

                log.info(f"[login] User logged in successfully: {user_data}")
                
                # Update order field by incrementing it by 1
                sql_update_order = """
                UPDATE t_sys_user 
                SET `order` = COALESCE(`order`, 0) + 1, update_time = NOW()
                WHERE eid = :eid
                """
                order_res = self.primary_db_manager.execute_update(
                    sql_update_order,
                    {"eid": req.username}
                )
                if not order_res.success:
                    log.warning(f"[login] Failed to update order for user {req.username}: {order_res.error['message']}")
                
                # Insert login log record
                sql_insert_log = """
                INSERT INTO t_sys_user_login_log (user_name, eid, email, basic_order, login_time, solu_group)
                VALUES (:user_name, :eid, :email, 1, NOW(), :solu_group)
                """
                log_res = self.primary_db_manager.execute_update(
                    sql_insert_log,
                    {
                        "user_name": user_data['user_name'],
                        "eid": req.username,
                        "email": user_data['email'],
                        "solu_group": user_data['solu_group']
                    }
                )
                if not log_res.success:
                    log.warning(f"[login] Failed to insert login log for user {req.username}: {log_res.error['message']}")

                return user_data

        except Exception as e:
            log.error(f"[login] Error processing login for user {req.username}: {str(e)}")
            raise

    @cost_time_without_pre_log
    def register(self, req: ReqVo.AuthRegister):
        try:
            import time
            current_time = time.time()
            
            user_lock = self._get_user_lock(req.eid)
            with user_lock:
                # 防重复注册检查
                last_register_time = self._sso_login_cache.get(f"register_{req.eid}", 0)
                if current_time - last_register_time < 2:
                    log.warning(f"[register] Duplicate register detected for user {req.eid}, ignoring")
                    sql_check_eid = """
                    SELECT * FROM t_sys_user WHERE eid = :eid
                    """
                    res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})
                    return res.data[0] if res.success and res.data else None
                
                self._sso_login_cache[f"register_{req.eid}"] = current_time
                
                pwd_str = req.password if isinstance(req.password, str) else req.password.decode()
                pwd_bytes = pwd_str.encode('utf-8')

                hashed_pwd_bytes = bcrypt.hashpw(pwd_bytes, bcrypt.gensalt())
                hashed_pwd_str = hashed_pwd_bytes.decode('utf-8')

                sql_check_eid = """
                SELECT * FROM t_sys_user WHERE eid = :eid
                """
                res = self.primary_db_manager.execute_query(
                    sql_check_eid,
                    {"eid": req.eid}
                )

                if not res.success:
                    log.error(f"[register] Failed to check eid: {res.error['message']}")
                    raise Exception(f"[register] Failed to check eid: {res.error['message']}")

                if len(res.data) > 1:
                    sql_delete_eid = """
                    DELETE FROM t_sys_user
                    WHERE LOWER(eid) = LOWER(:eid)
                    AND id NOT IN (
                        SELECT min_id FROM (
                            SELECT MIN(id) AS min_id
                            FROM t_sys_user
                            WHERE LOWER(eid) = LOWER(:eid)
                        ) AS subquery
                    )
                    """
                    delete_res = self.primary_db_manager.execute_update(
                        sql_delete_eid,
                        {"eid": req.eid}
                    )
                    if not delete_res.success:
                        log.error(f"[register] Failed to delete duplicate eid: {delete_res.error['message']}")
                        raise Exception(f"[register] Failed to delete duplicate eid: {delete_res.error['message']}")
                    
                    res = self.primary_db_manager.execute_query(
                        sql_check_eid,
                        {"eid": req.eid}
                    )
                    if not res.success:
                        log.error(f"[register] Failed to recheck eid after deletion: {res.error['message']}")
                        raise Exception(f"[register] Failed to recheck eid after deletion: {res.error['message']}")

                if len(res.data) == 0:
                    sql_insert = """
                    INSERT INTO t_sys_user (
                        eid, user_name, email, password, solu_group, `status`
                    ) VALUES (
                        :eid, :user_name, :email, :password, :solu_group, 0
                    )
                    """
                    insert_res = self.primary_db_manager.execute_update(sql_insert, {
                        "eid": req.eid,
                        "user_name": req.user_name,
                        "email": req.email,
                        "password": hashed_pwd_str,
                        "solu_group": req.solu_group
                    })
                    if not insert_res.success:
                        log.error(f"[register] Failed to insert new user: {insert_res.error['message']}")
                        raise Exception(f"[register] Failed to insert new user: {insert_res.error['message']}")
                else:
                    existing_group = res.data[0].get('solu_group', '')
                    group_changed = existing_group != req.solu_group
                    sql_update = """
                    UPDATE t_sys_user
                    SET user_name = :user_name, email = :email,
                        password = :password, solu_group = :solu_group,
                        prev_solu_group = CASE WHEN :group_changed = 1 THEN :existing_group ELSE prev_solu_group END,
                        status = CASE WHEN :group_changed = 1 THEN 0 ELSE status END
                    WHERE LOWER(eid) = LOWER(:eid)
                    """
                    update_res = self.primary_db_manager.execute_update(sql_update, {
                        "eid": req.eid,
                        "user_name": req.user_name,
                        "email": req.email,
                        "password": hashed_pwd_str,
                        "solu_group": req.solu_group,
                        "group_changed": 1 if group_changed else 0,
                        "existing_group": existing_group
                    })
                    if not update_res.success:
                        log.error(f"[register] Failed to update user: {update_res.error['message']}")
                        raise Exception(f"[register] Failed to update user: {update_res.error['message']}")

                final_res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})
                if not final_res.success or not final_res.data:
                    log.error("[register] Register failed: User not found after operation")
                    raise Exception("[register] Register failed: User not found after operation")

                return final_res.data[0]

        except Exception as e:
            log.error(f"[register] Error processing registration for eid {req.eid}: {str(e)}")
            raise

    def _get_user_lock(self, user_id):
        with self._locks_lock:
            if user_id not in self._user_locks:
                self._user_locks[user_id] = threading.Lock()
            return self._user_locks[user_id]

    @cost_time_without_pre_log
    def logout(self, req: ReqVo.AuthLogout):
        # logout
         return "Logout successful"

    @cost_time_without_pre_log
    def sso_login(self, req: ReqVo.AuthSSOLogin):
        try:
            log.info(f"[sso_login] Starting SSO login for eid: {req.eid}")
            
            import time
            current_time = time.time()
            
            user_lock = self._get_user_lock(req.eid)
            with user_lock:
                last_call_time = self._sso_login_cache.get(req.eid, 0)
                if current_time - last_call_time < 30:
                    log.warning(f"[sso_login] Duplicate call detected for eid: {req.eid}, ignoring")
                    sql_check_eid = """
                    SELECT eid, id, email, status, user_name, solu_group, sso_order
                    FROM t_sys_user
                    WHERE eid = :eid
                    """
                    res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})
                    return res.data[0] if res.success and res.data else None
                
                self._sso_login_cache[req.eid] = current_time
            
            sql_check_eid = """
            SELECT eid, id, email, status, user_name, solu_group, sso_order
            FROM t_sys_user
            WHERE eid = :eid
            """
            res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})

            if not res.success:
                log.error(f"[sso_login] Database query failed: {res.error['message']}")
                raise Exception(f"Database query failed: {res.error['message']}")

            if len(res.data) > 1:
                log.warning(f"[sso_login] Found {len(res.data)} duplicate records for eid: {req.eid}")
                sql_delete_duplicates = """
                DELETE FROM t_sys_user
                WHERE eid = :eid AND id NOT IN (
                    SELECT min_id FROM (
                        SELECT MIN(id) AS min_id FROM t_sys_user WHERE eid = :eid
                    ) AS subquery
                )
                """
                self.primary_db_manager.execute_update(sql_delete_duplicates, {"eid": req.eid})
                res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})

            if res.data:
                current_sso_order = res.data[0].get('sso_order', 0)
                log.info(f"[sso_login] User exists with current sso_order: {current_sso_order}")
                
                sql_update_order = """
                UPDATE t_sys_user 
                SET sso_order = COALESCE(sso_order, 0) + 1, update_time = NOW()
                WHERE eid = :eid
                """
                update_res = self.primary_db_manager.execute_update(sql_update_order, {"eid": req.eid})
                
                if not update_res.success:
                    log.error(f"[sso_login] Failed to update sso_order: {update_res.error['message']}")
                
                final_res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})
                if final_res.success and final_res.data:
                    new_sso_order = final_res.data[0].get('sso_order', 0)
                    log.info(f"[sso_login] Updated sso_order from {current_sso_order} to {new_sso_order}")
                    user_data = final_res.data[0]
                else:
                    user_data = res.data[0]
                
                # Insert login log record
                sql_insert_log = """
                INSERT INTO t_sys_user_login_log (user_name, eid, email, sso_order, login_time, solu_group)
                VALUES (:user_name, :eid, :email, 1, NOW(), :solu_group)
                """
                log_res = self.primary_db_manager.execute_update(
                    sql_insert_log,
                    {
                        "user_name": user_data['user_name'],
                        "eid": req.eid,
                        "email": user_data['email'],
                        "solu_group": user_data['solu_group']
                    }
                )
                if not log_res.success:
                    log.warning(f"[sso_login] Failed to insert login log for user {req.eid}: {log_res.error['message']}")
                
                return user_data
            else:
                log.info(f"[sso_login] User does not exist, creating new user")
                sql_insert = """
                INSERT INTO t_sys_user (eid, user_name, email, solu_group, status, sso_order, approval_time, update_time)
                VALUES (:eid, :name, :email, 'Solu-Group2', 2, 1, NULL, NOW())
                """
                insert_res = self.primary_db_manager.execute_update(sql_insert, {
                    "eid": req.eid,
                    "name": req.name,
                    "email": req.email
                })
                
                if not insert_res.success:
                    log.error(f"[sso_login] Failed to create new user: {insert_res.error['message']}")
                    raise Exception(f"Failed to create new user: {insert_res.error['message']}")

                final_res = self.primary_db_manager.execute_query(sql_check_eid, {"eid": req.eid})
                if final_res.success and final_res.data:
                    log.info(f"[sso_login] Created new user with sso_order: 1")
                    user_data = final_res.data[0]
                    
                    # Insert login log record
                    sql_insert_log = """
                    INSERT INTO t_sys_user_login_log (user_name, eid, email, sso_order, login_time, solu_group)
                    VALUES (:user_name, :eid, :email, 1, NOW(), :solu_group)
                    """
                    log_res = self.primary_db_manager.execute_update(
                        sql_insert_log,
                        {
                            "user_name": user_data['user_name'],
                            "eid": req.eid,
                            "email": user_data['email'],
                            "solu_group": user_data['solu_group']
                        }
                    )
                    if not log_res.success:
                        log.warning(f"[sso_login] Failed to insert login log for user {req.eid}: {log_res.error['message']}")
                    
                    return user_data
                return None

        except Exception as e:
            log.error(f"[sso_login] Error processing SSO login for eid {req.eid}: {str(e)}")
            raise

