
import project


def test_add_book(monkeypatch, tmp_path):
    monkeypatch.setattr(
        project, "FILE_NAME", str(tmp_path / "books.csv")
    )
    project.books.clear()

    inputs = iter(["101", "Python Programming", "Harry"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    project.add_book()

    assert len(project.books) == 1
    assert project.books[0]["id"] == "101"


def test_duplicate_book_id(monkeypatch, tmp_path):
    monkeypatch.setattr(
        project, "FILE_NAME", str(tmp_path / "books.csv")
    )
    project.books.clear()

    project.books.append({
        "id": "101",
        "title": "Python",
        "author": "Harry",
        "issued": False,
        "student": ""
    })

    monkeypatch.setattr("builtins.input", lambda _: "101")
    project.add_book()

    assert len(project.books) == 1


def test_issue_book(monkeypatch, tmp_path):
    monkeypatch.setattr(
        project, "FILE_NAME", str(tmp_path / "books.csv")
    )
    project.books.clear()

    project.books.append({
        "id": "101",
        "title": "Python",
        "author": "Harry",
        "issued": False,
        "student": ""
    })

    inputs = iter(["101", "Rahul"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    project.issue_book()

    assert project.books[0]["issued"] is True


def test_return_book(monkeypatch, tmp_path):
    monkeypatch.setattr(
        project, "FILE_NAME", str(tmp_path / "books.csv")
    )
    project.books.clear()

    project.books.append({
        "id": "101",
        "title": "Python",
        "author": "Harry",
        "issued": True,
        "student": "Rahul"
    })

    monkeypatch.setattr("builtins.input", lambda _: "101")
    project.return_book()

    assert project.books[0]["issued"] is False


def test_delete_book(monkeypatch, tmp_path):
    monkeypatch.setattr(
        project, "FILE_NAME", str(tmp_path / "books.csv")
    )
    project.books.clear()

    project.books.append({
        "id": "101",
        "title": "Python",
        "author": "Harry",
        "issued": False,
        "student": ""
    })

    monkeypatch.setattr("builtins.input", lambda _: "101")
    project.delete_book()

    assert len(project.books) == 0
