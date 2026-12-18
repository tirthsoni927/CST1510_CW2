from app_model.db import connect_database
from app_model.records import add_record, update_record, delete_record
from app_model.records import count_records, get_all_records


def setup_database(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    conn.execute("CREATE TABLE records (name TEXT, stargazers_count INTEGER)")
    conn.commit()
    return conn


def test_add_record(tmp_path):
    conn = setup_database(tmp_path)
    add_record(conn, {"name": "test_repo", "stargazers_count": 100})
    assert count_records(conn) == 1
    conn.close()


def test_update_record(tmp_path):
    conn = setup_database(tmp_path)
    add_record(conn, {"name": "test_repo", "stargazers_count": 100})
    update_record(conn, 1, "stargazers_count", 200)
    df = get_all_records(conn)
    assert df.iloc[0]["stargazers_count"] == 200
    conn.close()


def test_delete_record(tmp_path):
    conn = setup_database(tmp_path)
    add_record(conn, {"name": "test_repo", "stargazers_count": 100})
    delete_record(conn, 1)
    assert count_records(conn) == 0
    conn.close()