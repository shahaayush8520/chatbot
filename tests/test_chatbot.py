import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from chatbot import get_response


def test_mobile_query_returns_link():
    response = get_response("mobile")
    assert "flipkart.com" in response.lower()
    assert "href" in response.lower()
