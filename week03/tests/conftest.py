import os


os.environ["DATABASE_URL"] = "sqlite:///./test_documents.db"

import pytest

from database import Base, engine
from models import Document

#@pytest.fixture(scope="session", autouse=True)
@pytest.fixture(autouse=True)
def setup_test_database() :
    Base.metadata.create_all(bind=engine)

    yield

    Base.metadata.drop_all(bind=engine)
    engine.dispose()

