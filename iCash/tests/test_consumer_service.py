"""
Unit tests for consumer_service.py

Tests use mocking to isolate service logic from SQLAlchemy models.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch


class TestConsumerService:
    """Test cases for consumer service functions."""

    @pytest.mark.asyncio
    async def test_get_all_customers(self, mock_db_session, sample_customer):
        """Test retrieving all customers from the database."""
        from app.services.consumer_service import get_all_customers
        
        # Setup mock to return a list of customers
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = [sample_customer]
        mock_db_session.execute.return_value = mock_result
        
        result = await get_all_customers(mock_db_session)
        
        assert len(result) == 1
        assert result[0].id == sample_customer.id
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_customer_by_id_found(self, mock_db_session, sample_customer):
        """Test retrieving a customer by ID when customer exists."""
        from app.services.consumer_service import get_customer_by_id
        
        # Setup mock to return the customer
        mock_result = MagicMock()
        mock_result.scalars.return_value.first.return_value = sample_customer
        mock_db_session.execute.return_value = mock_result
        
        result = await get_customer_by_id(mock_db_session, sample_customer.id)
        
        assert result is not None
        assert result.id == sample_customer.id
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_customer_by_id_not_found(self, mock_db_session):
        """Test retrieving a customer by ID when customer does not exist."""
        from app.services.consumer_service import get_customer_by_id
        
        # Setup mock to return None (customer not found)
        mock_result = MagicMock()
        mock_result.scalars.return_value.first.return_value = None
        mock_db_session.execute.return_value = mock_result
        
        result = await get_customer_by_id(mock_db_session, "non-existent-id")
        
        assert result is None
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_add_customer(self, mock_db_session, sample_customer_id):
        """Test adding a new customer to the database."""
        # Mock the Customer model to avoid SQLAlchemy mapper issues
        mock_customer = MagicMock()
        mock_customer.id = sample_customer_id
        
        with patch('app.services.consumer_service.Customer') as MockCustomer:
            MockCustomer.return_value = mock_customer
            
            from app.services.consumer_service import add_customer
            result = await add_customer(mock_db_session, sample_customer_id)
            
            # Verify the customer was added and committed
            mock_db_session.add.assert_called_once_with(mock_customer)
            mock_db_session.commit.assert_called_once()
            mock_db_session.flush.assert_called_once()
            
            # Check the returned customer has the correct ID
            assert result.id == sample_customer_id
