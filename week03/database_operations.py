from database import SessionLocal
from models import Document
from text_processing import count_words

def create_document(text:str) -> int:

    session =SessionLocal()
    try:
        doc1 = Document(
            text=text,
            word_count= count_words(text)
        )
    
        session.add(doc1)
        session.commit()

        session.refresh(doc1)

        return doc1.id
    except Exception:
        session.rollback()
        raise

    finally:
        session.close()
