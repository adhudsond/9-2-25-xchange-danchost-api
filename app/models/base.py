"""ORM object base model class module."""
import datetime
from sqlalchemy import Integer, TIMESTAMP
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class BaseORMModel(DeclarativeBase):
    """Base model for all orm entities."""
    id: Mapped[int] = mapped_column(Integer(), primary_key=True, autoincrement=True)
    created_at: Mapped[datetime.datetime] = mapped_column(
        TIMESTAMP, 
        default=datetime.datetime.now(), 
        nullable=False
    )
    updated_at: Mapped[datetime.datetime] = mapped_column(
        TIMESTAMP, 
        default=datetime.datetime.now(), 
        nullable=False,
        onupdate= datetime.datetime.now
    )    
