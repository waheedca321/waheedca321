from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent


def test_profile_readme_links_and_sanitization():
    text = (ROOT / "README.md").read_text(encoding="utf-8")

    expected_urls = [
        "https://www.linkedin.com/in/waheed-ahmad-finance/",
        "https://github.com/waheedca321/bank-gateway-tieout-validator",
        "https://github.com/waheedca321/monthly-close-reconciliation-gate",
        "https://github.com/waheedca321/qbo-xero-bank-recon-showcase",
    ]
    for url in expected_urls:
        assert url in text, f"Missing expected URL: {url}"

    # Verify zero local paths, phone numbers, or email addresses appear in profile README
    assert not re.search(r"(?<![A-Za-z])[A-Za-z]:[/\\]", text)
    assert not re.search(r"\+\d{1,3}[\s-]?\d{3}", text)
    assert "@" not in text
