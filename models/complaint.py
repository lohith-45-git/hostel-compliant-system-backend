from sqlalchemy import (
    Column,
    Integer,
    String,
)

from database import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String)
    description = Column(String)

    category = Column(String)

    priority = Column(String, default="Medium")

    status = Column(String, default="Pending")

    owner = Column(String)