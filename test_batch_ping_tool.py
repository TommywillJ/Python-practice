# test_ping.py
import pytest
from unittest.mock import patch, MagicMock
import subprocess
from batch_ping_tool import get_ip, ping_ip

def test_get_ip_two_ips(tmp_path):
    f = tmp_path / "ip.txt"
    f.write_text("1.1.1.1\n2.2.2.2\n", encoding="utf‑8")
    res = get_ip(str(f))
    assert res == ["1.1.1.1","2.2.2.2"]

def test_get_ip_skip_comment(tmp_path):
    f = tmp_path / "ip.txt"
    f.write_text("#注释\n1.1.1.1\n", encoding="utf‑8")
    res = get_ip(str(f))
    assert res == ["1.1.1.1"]

def test_get_ip_empty_file(tmp_path):
    f = tmp_path / "ip.txt"
    f.write_text("", encoding="utf‑8")
    res = get_ip(str(f))
    assert res == []

@patch("batch_ping.subprocess.run")
def test_ping_online(mock_run):
    mock_run.return_value = MagicMock(returncode=0)
    _, ok = ping_ip("127.0.0.1")
    assert ok is True

@patch("batch_ping.subprocess.run")
def test_ping_offline(mock_run):
    mock_run.return_value = MagicMock(returncode=1)
    _, ok = ping_ip("1.1.1.1")
    assert ok is False
