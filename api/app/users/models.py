import uuid
from datetime import datetime

from sqlalchemy import String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uidd4)
    nome: Mapped[str | None] = mapped_column(String(120))
    email : Mapped[str] = mapped_column(String(255), unique=True)
    senha_Hash: Mapped[str] = mapped_column(String(255))
    