"""Tests for brands endpoint."""


def test_get_all_brands(client, mock_brands_request):
    """Test getting all brands."""
    response = client.get("/brands/")
    assert response.status_code == 200
    data = response.json()
    assert "Real Estate" in data
    assert "Automotive" in data
    assert len(data["Real Estate"]) == 2
    assert len(data["Automotive"]) == 1


def test_include_filter(client, mock_brands_request):
    """Test include filter returns only specified verticals."""
    response = client.get("/brands/?include=Automotive")
    assert response.status_code == 200
    data = response.json()
    assert "Automotive" in data
    assert "Real Estate" not in data


def test_exclude_filter(client, mock_brands_request):
    """Test exclude filter removes specified verticals."""
    response = client.get("/brands/?exclude=Real Estate")
    assert response.status_code == 200
    data = response.json()
    assert "Automotive" in data
    assert "Real Estate" not in data


def test_both_filters_fails(client):
    """Test that using both include and exclude returns 400."""
    response = client.get("/brands/?include=Automotive&exclude=Real Estate")
    assert response.status_code == 400
    assert "Cannot use both" in response.json()["detail"]
