from database import SessionLocal
from models import Document
from database_operations import create_document
from text_processing import count_words




def test_create_document():
    text = "Hello world from SQLAlchemy"

    document_id= create_document(text)

    assert isinstance(document_id,int)
    assert document_id > 0

    session = SessionLocal()

    try:
        document = session.get(Document, document_id)

        assert document is not None

        assert document.text == text

        assert document.word_count == count_words(text)


        #pass
    finally:
        session.close()


#document_id= create_document(
#    text="Hello world from SQLAlchemy")

#print (f"Created document with ID:{document_id}")

