from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from apscheduler.schedulers.background import BackgroundScheduler

from backend.common.db_util import DatabaseManager
from backend.common.handle_exceptions_decorator import handle_exceptions
from backend.entity.base.Log import log
from backend.entity.base.Result import Result
from backend.settings import sg_mysql_settings

router = APIRouter(prefix="/notification", tags=["Notification"])
db = DatabaseManager(sg_mysql_settings)


def expire_notifications():
    res = db.execute_update(
        "UPDATE t_notification SET is_active=0 WHERE is_active=1 AND expire_time IS NOT NULL AND expire_time <= NOW()"
    )
    if res and res.success and res.data.get("affected_rows", 0) > 0:
        log.info(f"[Notification] Expired {res.data['affected_rows']} notification(s)")


scheduler = BackgroundScheduler()
scheduler.add_job(expire_notifications, "interval", seconds=30, id="expire_notifications", misfire_grace_time=30)


def start_scheduler():
    if not scheduler.running:
        scheduler.start()
        log.info("[Notification] Scheduler started")


def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown(wait=False)
        log.info("[Notification] Scheduler stopped")


class NotificationCreate(BaseModel):
    title: str
    content: Optional[str] = None
    type: Optional[str] = "info"
    expire_seconds: Optional[int] = None  # None means never expire


@router.get("/list")
@handle_exceptions
def get_notifications():
    res = db.execute_query(
        """SELECT id, title, content, type, create_time, expire_time
           FROM t_notification
           WHERE is_active=1 AND (expire_time IS NULL OR expire_time > NOW())
           ORDER BY create_time DESC LIMIT 20"""
    )
    return Result.ok(res.data if res.success else [])


@router.get("/list/all")
@handle_exceptions
def get_all_notifications():
    res = db.execute_query(
        """SELECT id, title, content, type, is_active, create_time, expire_time
           FROM t_notification
           ORDER BY create_time DESC LIMIT 100"""
    )
    return Result.ok(res.data if res.success else [])


@router.post("/create")
@handle_exceptions
def create_notification(req: NotificationCreate):
    res = db.execute_insert(
        """INSERT INTO t_notification (title, content, type, expire_time)
           VALUES (:title, :content, :type,
                  CASE WHEN :expire_seconds IS NOT NULL
                       THEN DATE_ADD(NOW(), INTERVAL :expire_seconds SECOND)
                       ELSE NULL END)""",
        {"title": req.title, "content": req.content, "type": req.type, "expire_seconds": req.expire_seconds}
    )
    return Result.ok(res.data if res.success else None)


@router.delete("/delete/{notification_id}")
@handle_exceptions
def delete_notification(notification_id: int):
    res = db.execute_update(
        "UPDATE t_notification SET is_active=0 WHERE id=:id",
        {"id": notification_id}
    )
    return Result.ok(res.data if res.success else None)


@router.delete("/remove/{notification_id}")
@handle_exceptions
def remove_notification(notification_id: int):
    res = db.execute_update(
        "DELETE FROM t_notification WHERE id=:id",
        {"id": notification_id}
    )
    return Result.ok(res.data if res.success else None)
