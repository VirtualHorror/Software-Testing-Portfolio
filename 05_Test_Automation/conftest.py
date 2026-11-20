import pytest
import os
import sys

# Ensure its_app backend is in python path
backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../its_app/backend"))
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from app import create_app
from app.db.init import init_db
from app.db.seed import seed_db, seed_rate_settings

@pytest.fixture(scope="session")
def app():
    """Create test application."""
    test_app = create_app()
    test_app.config.update({
        "TESTING": True,
    })
    return test_app

@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()

@pytest.fixture
def admin_headers():
    """Headers for authenticated admin requests."""
    return {
        "Authorization": "Bearer admin123",
        "Content-Type": "application/json"
    }
