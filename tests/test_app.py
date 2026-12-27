import requests
from unittest.mock import patch, Mock

from app import check_ollama_running


def test_ollama_running():
    """Test when Ollama is available."""
    with patch("app.requests.get") as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        assert check_ollama_running() is True


def test_ollama_not_running():
    """Test when Ollama is unavailable."""
    with patch(
        "app.requests.get",
        side_effect=requests.exceptions.ConnectionError
    ):
        assert check_ollama_running() is False