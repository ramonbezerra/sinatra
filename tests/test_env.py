from app.core.config import get_settings

def test_env():
    print(get_settings().DATABASE_URL)
    assert "test.db" in get_settings().DATABASE_URL