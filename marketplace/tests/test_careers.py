"""Tests for careers endpoint."""


def test_get_all_careers(client, mock_playwright):
    """Test getting all careers."""
    response = client.get("/careers/")
    assert response.status_code == 200
    data = response.json()
    assert "Zürich, Switzerland" in data
    assert "Belgrade, Serbia" in data
    assert len(data["Zürich, Switzerland"]) == 2
    assert len(data["Belgrade, Serbia"]) == 1


def test_include_filter(client, mock_playwright):
    """Test include filter returns only specified locations."""
    response = client.get("/careers/?include=Zürich, Switzerland")
    assert response.status_code == 200
    data = response.json()
    assert "Zürich, Switzerland" in data
    assert "Belgrade, Serbia" not in data


def test_exclude_filter(client, mock_playwright):
    """Test exclude filter removes specified locations."""
    response = client.get("/careers/?exclude=Belgrade, Serbia")
    assert response.status_code == 200
    data = response.json()
    assert "Zürich, Switzerland" in data
    assert "Belgrade, Serbia" not in data


def test_both_filters_fails(client):
    """Test that using both include and exclude returns 400."""
    response = client.get("/careers/?include=Zürich, Switzerland&exclude=Belgrade, Serbia")
    assert response.status_code == 400
    assert "Cannot use both" in response.json()["detail"]
