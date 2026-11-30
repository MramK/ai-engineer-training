from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Document(Base):
    __tablename__= "documents"

    id: Mapped[int] = mapped_column (Integer, primary_key=True)
    text: Mapped[str] = mapped_column (Text, nullable= False)
    word_count: Mapped[int] = mapped_column(Integer, nullable=False)