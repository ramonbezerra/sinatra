# tests/conftest.py
import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker
from alembic import command
from alembic.config import Config

from app.main import app
from app.dependencies import get_db
from app.core.config import get_settings
from app.db.database import engine

@pytest.fixture(scope="session", autouse=True)
def migrated_db():
    get_settings.cache_clear()
    cfg = Config("alembic.ini")
    command.upgrade(cfg, "head")
    yield
    engine.dispose()

@pytest.fixture
def db():
    get_settings.cache_clear()
    conn = engine.connect()
    tx = conn.begin()
    session = sessionmaker(
        bind=conn, join_transaction_mode="create_savepoint"
    )()
    yield session
    session.close()
    tx.rollback()
    conn.close()

@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()