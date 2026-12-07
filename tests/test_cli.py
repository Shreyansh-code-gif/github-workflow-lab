import json

from release_validator.cli import main


def test_cli_accepts_valid_file(tmp_path, capsys):
    metadata_file = tmp_path / "release.json"
    metadata_file.write_text(
        json.dumps({"tag_name": "v1.2.3", "name": "Release 1.2.3"}),
        encoding="utf-8",
    )

    assert main([str(metadata_file)]) == 0
    assert "Valid release metadata" in capsys.readouterr().out


def test_cli_reports_invalid_metadata(tmp_path, capsys):
    metadata_file = tmp_path / "release.json"
    metadata_file.write_text('{"tag_name":"bad","name":""}', encoding="utf-8")

    assert main([str(metadata_file)]) == 1
    assert "tag_name must be" in capsys.readouterr().err


def test_cli_reports_invalid_json(tmp_path, capsys):
    metadata_file = tmp_path / "release.json"
    metadata_file.write_text("{not-json", encoding="utf-8")

    assert main([str(metadata_file)]) == 2
    assert "invalid JSON" in capsys.readouterr().err


def test_cli_reports_missing_file(tmp_path, capsys):
    missing_file = tmp_path / "missing.json"

    assert main([str(missing_file)]) == 2
    assert "file not found" in capsys.readouterr().err


def test_cli_reports_path_that_cannot_be_read_as_a_file(tmp_path, capsys):
    directory = tmp_path / "a-directory"
    directory.mkdir()

    assert main([str(directory)]) == 2
    assert "could not read file" in capsys.readouterr().err


def test_cli_reports_non_utf8_file(tmp_path, capsys):
    metadata_file = tmp_path / "release.json"
    metadata_file.write_bytes(b"\xff\xfe")

    assert main([str(metadata_file)]) == 2
    assert "not valid UTF-8" in capsys.readouterr().err
