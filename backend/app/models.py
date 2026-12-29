from sqlalchemy import Integer, Text, String

from sqlalchemy.orm import Mapped, mapped_column

from pgvector.sqlalchemy import Vector

from app.database import Base


class DocumentChunk(Base):

    __tablename__ = "document_chunks"

    # Unique identifier for each chunk.
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    # Original document filename.
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Actual text contained in the chunk.
    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Original document type.
    source: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Original page or paragraph.
    source_location: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Numerical representation of the chunk.
    embedding: Mapped[list[float]] = mapped_column(
        Vector(768),
        nullable=False
    )
