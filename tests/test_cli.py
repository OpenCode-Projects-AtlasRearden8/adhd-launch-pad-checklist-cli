"""Tests for launchpad CLI integration."""
import sys
import os, tempfile, shutil
sys.path.insert(0, "/workspace/opencode-lab/adhd-launch-pad-checklist-cli")

from launchpad.cli import main


def setup_cli_test():
    """Set up temporary home for CLI testing."""
    tmpdir = tempfile.mkdtemp()
    old_home = os.environ.get("HOME")
    os.environ["HOME"] = tmpdir
    return tmpdir


def teardown_cli_test(tmpdir, old_home):
    if old_home:
        os.environ["HOME"] = old_home
    else:
        del os.environ["HOME"]
    shutil.rmtree(tmpdir)


def test_cli_help():
    """Test CLI shows help."""
    tmpdir = setup_cli_test()
    try:
        # Should exit with 0 on help
        import io
        from contextlib import redirect_stdout, redirect_stderr
        f = io.StringIO()
        with redirect_stdout(f):
            try:
                main(["--help"])
            except SystemExit as e:
                pass
        output = f.getvalue()
        assert "launchpad" in output
        assert "checklists" in output
    finally:
        teardown_cli_test(tmpdir, os.environ.get("HOME"))


def test_cli_create_list_show():
    """Test create, list, show commands."""
    tmpdir = setup_cli_test()
    try:
        # Create
        main(["create", "mymorning"])
        # List
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            main(["list"])
        assert "mymorning" in f.getvalue()
        # Show
        f = io.StringIO()
        with redirect_stdout(f):
            main(["show", "mymorning"])
        output = f.getvalue()
        assert "mymorning" in output
        assert "keys" in output
        assert "wallet" in output
    finally:
        teardown_cli_test(tmpdir, os.environ.get("HOME"))


def test_cli_add_remove():
    """Test add and remove commands."""
    tmpdir = setup_cli_test()
    try:
        main(["create", "test"])
        main(["add", "test", "water bottle"])
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            main(["show", "test"])
        assert "water bottle" in f.getvalue()
        main(["remove", "test", "water bottle"])
        f = io.StringIO()
        with redirect_stdout(f):
            main(["show", "test"])
        assert "water bottle" not in f.getvalue()
    finally:
        teardown_cli_test(tmpdir, os.environ.get("HOME"))


def test_cli_check_and_streak():
    """Test check and streak commands."""
    tmpdir = setup_cli_test()
    try:
        main(["create", "streaktest"])
        main(["check", "streaktest", "keys"])
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            main(["streak", "streaktest"])
        assert "Streak" in f.getvalue()
    finally:
        teardown_cli_test(tmpdir, os.environ.get("HOME"))


def test_cli_export():
    """Test export command outputs printable checklist."""
    tmpdir = setup_cli_test()
    try:
        main(["create", "exporttest"])
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            main(["export", "exporttest"])
        output = f.getvalue()
        assert "By-the-Door Checklist" in output
        assert "keys" in output
        assert "wallet" in output
        assert "phone" in output
        assert "medication" in output
        assert "charger" in output
        assert "Progress:" in output
        assert "Print this checklist" in output
    finally:
        teardown_cli_test(tmpdir, os.environ.get("HOME"))


def test_cli_config():
    """Test config command saves AI settings."""
    tmpdir = setup_cli_test()
    try:
        import io
        from contextlib import redirect_stdout
        f = io.StringIO()
        with redirect_stdout(f):
            main(["config", "--endpoint", "http://localhost:1234", "--model", "mistral"])
        output = f.getvalue()
        assert "endpoint=http://localhost:1234" in output
        assert "model=mistral" in output
    finally:
        teardown_cli_test(tmpdir, os.environ.get("HOME"))