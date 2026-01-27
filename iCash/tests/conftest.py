"""
Pytest configuration and shared fixtures for iCash unit tests.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from datetime import datetime
from uuid import uuid4


# Mock settings for auth tests
@pytest.fixture
def mock_settings():
    """Mock settings for authentication tests."""
    settings = MagicMock()
    settings.SECRET_KEY = "test-secret-key-for-unit-tests"
    settings.ALGORITHM = "HS256"
    settings.ACCESS_TOKEN_EXPIRE_MINUTES = 30
    return settings


# Mock async database session
@pytest.fixture
def mock_db_session():
    """Create a mock async database session."""
    session = AsyncMock()
    session.execute = AsyncMock()
    session.commit = AsyncMock()
    session.flush = AsyncMock()
    session.add = MagicMock()
    session.scalar = AsyncMock()
    return session


# Sample test data fixtures
@pytest.fixture
def sample_customer_id():
    """Return a sample customer UUID string."""
    return str(uuid4())


@pytest.fixture
def sample_customer(sample_customer_id):
    """Create a mock customer object."""
    customer = MagicMock()
    customer.id = sample_customer_id
    customer.purchases = []
    return customer


@pytest.fixture
def sample_products():
    """Create a list of mock product objects."""
    products = []
    product_data = [
        ("Apple", 1.50),
        ("Banana", 0.75),
        ("Milk", 3.00),
        ("Bread", 2.50),
        ("Eggs", 4.00),
    ]
    for i, (name, price) in enumerate(product_data, start=1):
        product = MagicMock()
        product.id = i
        product.name = name
        product.price = price
        products.append(product)
    return products


@pytest.fixture
def sample_purchase(sample_customer_id, sample_products):
    """Create a mock purchase object."""
    purchase = MagicMock()
    purchase.id = 1
    purchase.supermarket_id = "SMKT001"
    purchase.customer_id = sample_customer_id
    purchase.timestamp = datetime.now()
    purchase.total_amount = sum(p.price for p in sample_products[:2])
    purchase.items = sample_products[:2]
    return purchase
