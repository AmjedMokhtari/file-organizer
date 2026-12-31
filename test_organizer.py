from organizer import organize


def test_sorts_by_type(tmp_path):
    (tmp_path / "photo.JPG").write_text("x")
    organize(tmp_path)
    assert (tmp_path / "Images" / "photo.JPG").exists()


def test_dry_run_moves_nothing(tmp_path):
    (tmp_path / "notes.txt").write_text("x")
    moves = organize(tmp_path, dry_run=True)
    assert len(moves) == 1
    assert (tmp_path / "notes.txt").exists()
    assert not (tmp_path / "Documents").exists()


def test_recursive_never_overwrites(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "a.txt").write_text("first")
    (tmp_path / "sub" / "a.txt").write_text("second")
    organize(tmp_path, recursive=True)
    saved = sorted(p.read_text() for p in (tmp_path / "Documents").iterdir())
    assert saved == ["first", "second"]
