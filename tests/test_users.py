from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user, get_user


def test_valid_registration(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    ok, message = register_user(conn, "testuser", "Test1234")
    assert ok is True
    assert get_user(conn, "testuser") is not None
    conn.close()


def test_duplicate_registration(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    register_user(conn, "testuser", "Test1234")
    ok, message = register_user(conn, "testuser", "Test1234")
    assert ok is False
    conn.close()


def test_short_password(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    ok, message = register_user(conn, "testuser", "abcd")
    assert ok is False
    conn.close()


def test_correct_login(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    register_user(conn, "testuser", "Test1234")
    ok, message = login_user(conn, "testuser", "Test1234")
    assert ok is True
    conn.close()


def test_wrong_password(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    register_user(conn, "testuser", "Test1234")
    ok, message = login_user(conn, "testuser", "Wrong123")
    assert ok is False
    conn.close()