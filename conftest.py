import os
import tempfile
import pytest
from fastapi.testclient import TestClient

temp_db = tempfile.mktemp(suffix=".db")

os.environ["DB_PATH"] = temp_db

from main import app, init_db

@pytest.fixture(scope="function", autouse=True)
def setup_teardown():

    init_db()

    yield

    if os.path.exists(temp_db):
        os.remove(temp_db)

@pytest.fixture
def client():
    return TestClient(app)