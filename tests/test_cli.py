import subprocess
import sys
import tempfile
from pathlib import Path

def run_cli(args):
    """Helper to run the emailparser CLI and return output + exit code."""
    result = subprocess.run(
        [sys.executable, "-m", "emailparser.cli"] + args,
        capture_output=True,
        text=True
    )
    return result

def test_cli_json(tmp_path: Path):
    # Sample .eml file for testing
    eml_content = """From: test@example.com
To: you@example.com
Subject: Test Email
Date: Tue, 23 Sep 2025 14:00:00 +0000

Hello, this is a test email body.
"""
    eml_file = tmp_path / "sample.eml"
    eml_file.write_text(eml_content)

    output_file = tmp_path / "result.json"
    result = run_cli([str(eml_file), "--output", str(output_file)])

    assert result.returncode == 0
    assert output_file.exists()
    content = output_file.read_text()
    assert "Test Email" in content
    assert "test@example.com" in content

def test_cli_csv(tmp_path: Path):
    eml_content = """From: test@example.com
To: you@example.com
Subject: Test Email
Date: Tue, 23 Sep 2025 14:00:00 +0000

Hello, this is a test email body.
"""
    eml_file = tmp_path / "sample.eml"
    eml_file.write_text(eml_content)

    output_file = tmp_path / "result.csv"
    result = run_cli([str(eml_file), "--output", str(output_file), "--csv"])

    assert result.returncode == 0
    assert output_file.exists()
    content = output_file.read_text()
    assert "Test Email" in content
    assert "you@example.com" in content
