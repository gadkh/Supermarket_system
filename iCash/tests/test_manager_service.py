"""
Unit tests for manager_service.py
"""
import pytest
from unittest.mock import AsyncMock, MagicMock


class TestManagerService:
    """Test cases for manager service functions."""

    @pytest.mark.asyncio
    async def test_get_unique_customers_count(self, mock_db_session):
        """Test retrieving the count of unique customers."""
        from app.services.manager_service import get_unique_customers_count
        
        # Setup mock to return a count
        expected_count = 42
        mock_db_session.scalar.return_value = expected_count
        
        result = await get_unique_customers_count(mock_db_session)
        
        assert result == expected_count
        mock_db_session.scalar.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_loyal_customers(self, mock_db_session, sample_customer_id):
        """Test retrieving customers with 3 or more purchases."""
        from app.services.manager_service import get_loyal_customers
        
        # Setup mock to return loyal customer IDs
        loyal_customer_ids = [sample_customer_id, "another-loyal-customer"]
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = loyal_customer_ids
        mock_db_session.execute.return_value = mock_result
        
        result = await get_loyal_customers(mock_db_session, limit=20, offset=0)
        
        assert len(result) == 2
        assert sample_customer_id in result
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_loyal_customers_with_pagination(self, mock_db_session):
        """Test loyal customers retrieval with custom limit and offset."""
        from app.services.manager_service import get_loyal_customers
        
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = []
        mock_db_session.execute.return_value = mock_result
        
        result = await get_loyal_customers(mock_db_session, limit=5, offset=10)
        
        assert result == []
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_top_products_dense(self, mock_db_session):
        """Test retrieving top N products by sales count using dense ranking."""
        from app.services.manager_service import get_top_products_dense
        
        # Setup mock to return top products
        mock_rows = [
            MagicMock(_mapping={"name": "Apple", "sales_count": 100, "rank": 1}),
            MagicMock(_mapping={"name": "Banana", "sales_count": 80, "rank": 2}),
            MagicMock(_mapping={"name": "Milk", "sales_count": 75, "rank": 3}),
        ]
        mock_result = MagicMock()
        mock_result.all.return_value = mock_rows
        mock_db_session.execute.return_value = mock_result
        
        result = await get_top_products_dense(mock_db_session, top_n=3)
        
        assert len(result) == 3
        assert result[0]["name"] == "Apple"
        assert result[0]["rank"] == 1
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_top_products_dense_empty(self, mock_db_session):
        """Test top products when no sales data exists."""
        from app.services.manager_service import get_top_products_dense
        
        mock_result = MagicMock()
        mock_result.all.return_value = []
        mock_db_session.execute.return_value = mock_result
        
        result = await get_top_products_dense(mock_db_session, top_n=3)
        
        assert result == []
