import pytest
from scanner import scan_url

def test_adds_scheme_when_missing():
    result = scan_url("example.com")
    assert result["normalised_url"] == "http://example.com"
    assert result["domain"] == "example.com"

def test_https_plain_domain_has_low_score():
    result = scan_url("https://example.com")
    assert result["risk_score"] == 0
    assert result["risk_level"] == "low"

def test_ip_address_is_flagged():
    result = scan_url("http://192.0.2.10/login")
    assert any("IP address" in item["message"] for item in result["reasons"])

def test_rejects_unsupported_scheme():
    with pytest.raises(ValueError):
        scan_url("ftp://example.com")

def test_rejects_empty_url():
    with pytest.raises(ValueError):
        scan_url("")

def test_at_symbol_is_flagged():
    result = scan_url("http://trusted.example@evil.example")
    assert any("@'" in item["message"] for item in result["reasons"])
