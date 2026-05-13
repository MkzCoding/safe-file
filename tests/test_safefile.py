import pytest
from main.safefile import SafeFile

def test_logs_to_custom_file(tmp_path):
    log_file = tmp_path / "custom_errors.txt"
    with pytest.raises(FileNotFoundError):
        with SafeFile("missing.txt","r",log_to="file",error_file=str(log_file)) as f:
            f.read()
    content = log_file.read_text()
    assert "FileNotFoundError" in content