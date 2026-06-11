from backend.common.db_util import DatabaseManager


class BaseService:
    def __init__(self, db_managers: list[DatabaseManager]):
        self.db_managers = db_managers
