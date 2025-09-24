import os
from emailparser import parser


def test_parse_email_basic(tmp_path):
    """Test that parsing a sample email extracts expected fields."""

    # Create a fake .eml file for testing
    eml_content = """\
From: test@example.com
To: you@example.com
Subject: Test Email
Date: Tue, 23 Sep 2025 14:00:00 +0000

Hello, this is a test email body.
"""
    eml_file = tmp_path / "sample.eml"
    eml_file.write_text(eml_content)

    # Run the parser
    result = parser.parse_email(str(eml_file))

    # Assertions
    assert result["from"] == "test@example.com"
    assert result["to"] == "you@example.com"
    assert result["subject"] == "Test Email"
    assert "Hello, this is a test email body." in result["body"]
    assert result["date"] == "2025-09-23T14:00:00+00:00"
    assert result["attachments"] == []
