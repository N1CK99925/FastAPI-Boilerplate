from datetime import datetime
from sqlalchemy import UniqueConstraint, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from src.app.db.database import Base

class User(Base):
    __tablename__: str = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(250), unique=True, index=True)
    username: Mapped[str] = mapped_column(String(69), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    is_active: Mapped[bool] = mapped_column(default=True)

    __table_args__: tuple[UniqueConstraint, ...] = (
        UniqueConstraint("email", name="uq_users_email"),
        UniqueConstraint("username", name="uq_users_username"),
    )
