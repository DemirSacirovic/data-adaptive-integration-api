"""Pytest configuration and fixtures."""

from unittest.mock import MagicMock

import pytest
import responses
from fastapi.testclient import TestClient

from src.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def mock_brands_html():
    """Mock HTML response for SMG brands page."""
    return """
    <html>
        <div class="wp-block-uagb-advanced-heading">Meet our Brands</div>
        <div>
            <div>
                <div class="portfolio-headings">Real Estate</div>
                <div class="wp-block-uagb-image">
                    <figure><a href="https://www.immoscout24.ch/en"></a></figure>
                </div>
                <div class="wp-block-uagb-image">
                    <figure><a href="https://flatfox.ch/c/en/"></a></figure>
                </div>
            </div>
            <div>
                <div class="portfolio-headings">Automotive</div>
                <div class="wp-block-uagb-image">
                    <figure><a href="https://www.autoscout24.ch/de"></a></figure>
                </div>
            </div>
        </div>
    </html>
    """


@pytest.fixture
def mock_brands_request(mock_brands_html):
    """Mock HTTP request for brands page."""
    with responses.RequestsMock() as rsps:
        rsps.add(
            responses.GET,
            "https://swissmarketplace.group",
            body=mock_brands_html,
            status=200,
        )
        yield rsps


@pytest.fixture
def mock_playwright(mocker):
    """Mock Playwright browser automation."""
    mock_pw = mocker.patch("src.careers.service.sync_playwright")

    jobs = [
        ("Senior Backend Engineer", "Zürich, Switzerland"),
        ("Frontend Developer", "Belgrade, Serbia"),
        ("Data Scientist", "Zürich, Switzerland"),
    ]

    mock_rows = []
    for title, location in jobs:
        mock_row = MagicMock()
        mock_title = MagicMock()
        mock_title.inner_text.return_value = title
        mock_location = MagicMock()
        mock_location.get_attribute.return_value = location
        mock_row.locator.side_effect = lambda s, t=mock_title, l=mock_location: t if "srJobListJobTitle" in s else l
        mock_rows.append(mock_row)

    mock_page = MagicMock()
    mock_page.locator.return_value.all.return_value = mock_rows

    mock_browser = MagicMock()
    mock_browser.new_page.return_value = mock_page

    mock_pw.return_value.__enter__.return_value.chromium.launch.return_value = mock_browser

    return mock_pw
