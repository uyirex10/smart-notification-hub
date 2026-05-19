from sqlalchemy.orm import Session


class BaseRepository:
    """
    Base repository containing shared DB operations.
    """

    def __init__(self, db: Session):
        self.db = db