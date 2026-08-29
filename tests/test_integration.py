import os
import urllib.request

import pytest


APP_URL = os.getenv("APP_URL", "http://127.0.0.1:5000/")


def test_application_is_available_and_shows_student_information():
    try:
        with urllib.request.urlopen(APP_URL, timeout=10) as response:
            page = response.read().decode("utf-8")
            status = response.status
    except OSError as error:
        pytest.fail(f"Application was unavailable at {APP_URL}: {error}")

    assert status == 200
    assert "Paulina Pavicic" in page
    assert "Algebra Bernays University" in page
