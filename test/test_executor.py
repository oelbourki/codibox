"""Tests for codibox. The Docker tests need a container: run examples/setup_example.sh first."""

import os
import subprocess

import pytest

from codibox import CodeExecutor

CHART = """
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.plot([1, 2, 3])
plt.savefig("temp_code_files/chart.png")
print("done")
"""

READ_CSV = """
import pandas as pd
df = pd.read_csv("data.csv")
print("total", df["a"].sum())
df.to_csv("result.csv", index=False)
"""


def _sandbox_running() -> bool:
    try:
        return CodeExecutor(backend="docker", container_name="sandbox").check_container()
    except FileNotFoundError:
        return False


@pytest.fixture(params=["host", pytest.param("docker", marks=pytest.mark.docker)])
def executor(request, tmp_path):
    if request.param == "docker" and not _sandbox_running():
        if os.environ.get("CODIBOX_REQUIRE_DOCKER"):
            pytest.fail("the sandbox container is not running")
        pytest.skip("the sandbox container is not running")
    return CodeExecutor(
        backend=request.param, container_name="sandbox", host_temp_dir=str(tmp_path / "out"), auto_install_deps=False
    )


@pytest.fixture
def csv_file(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text("a,b\n1,2\n3,4\n")
    return str(path)


def test_chart_is_returned(executor):
    result = executor.execute(CHART)
    assert result.success, result.stderr
    assert [os.path.basename(path) for path in result.images] == ["chart.png"]
    with open(result.images[0], "rb") as image:
        assert image.read(8) == b"\x89PNG\r\n\x1a\n"
    assert "done" in result.markdown


def test_input_file_is_readable_and_output_csv_is_returned(executor, csv_file):
    result = executor.execute(READ_CSV, input_files=[csv_file])
    assert result.success, result.stderr
    assert "total 4" in result.markdown
    assert [os.path.basename(path) for path in result.csv_files] == ["result.csv"]


def test_failing_code_is_reported(executor):
    result = executor.execute("raise ValueError('broken on purpose')")
    assert not result.success
    assert "broken on purpose" in result.stderr


@pytest.mark.docker
def test_docker_missing_input_file_is_an_error():
    if not _sandbox_running():
        pytest.skip("the sandbox container is not running")
    result = CodeExecutor(backend="docker", container_name="sandbox").execute("print(1)", input_files=["/no/such/file.csv"])
    assert not result.success
    assert "Input file not found" in result.stderr


@pytest.mark.docker
def test_docker_sandbox_has_no_network():
    if not _sandbox_running():
        pytest.skip("the sandbox container is not running")
    code = "import socket\nsocket.create_connection(('1.1.1.1', 53), timeout=3)"
    result = CodeExecutor(backend="docker", container_name="sandbox").execute(code)
    assert not result.success
    assert "unreachable" in result.stderr


def test_container_file_names_cannot_leave_the_host_directory(tmp_path, monkeypatch):
    executor = CodeExecutor(backend="docker")
    monkeypatch.setattr(executor, "_docker_list_files", lambda _: ["/work/../../evil.png", "/work/notes.txt"])
    monkeypatch.setattr(executor, "_docker_read_file", lambda _: b"data")
    fetched = executor._docker_fetch_files("/work", tmp_path / "images", {".png"})
    assert fetched == [tmp_path / "images" / "evil.png"]


def test_missing_container_explains_the_setup(monkeypatch):
    executor = CodeExecutor(backend="docker", container_name="missing")
    monkeypatch.setattr(executor, "check_container", lambda: False)
    result = executor.execute("print(1)")
    assert not result.success
    assert "auto_setup=True" in result.stderr


def test_sandbox_is_started_with_its_restrictions(monkeypatch):
    commands = []

    def fake_run(command, **kwargs):
        commands.append(command)
        return subprocess.CompletedProcess(command, 0, stdout="", stderr="")

    executor = CodeExecutor(backend="docker")
    monkeypatch.setattr(executor, "get_container_status", lambda: {"exists": False, "running": False})
    monkeypatch.setattr(executor, "_image_exists", lambda _: True)
    monkeypatch.setattr("codibox.executor.subprocess.run", fake_run)
    assert executor.setup_container()
    start = " ".join(commands[-1])
    for restriction in ("--network none", "--cap-drop all", "--pids-limit", "--tmpfs"):
        assert restriction in start


def test_markdown_image_links_are_resolved():
    executor = CodeExecutor(backend="host", auto_install_deps=False)
    markdown, mapping = executor._process_markdown_images("![png](temp_code_files/a.png)", ["/tmp/a.png"])
    assert markdown == "![png](/tmp/a.png)"
    assert mapping == {"a.png": "/tmp/a.png"}


def test_unknown_backend_is_rejected():
    with pytest.raises(ValueError, match="Invalid backend"):
        CodeExecutor(backend="cloud")
