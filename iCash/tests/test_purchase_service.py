"""
Unit tests for purchase_service.py

Tests use mocking to isolate service logic from SQLAlchemy models and database.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from uuid import uuid4


class TestPurchaseService:
    """Test cases for purchase service functions."""

    @pytest.mark.asyncio
    async def test_get_purchase_history(self, mock_db_session, sample_purchase):
        """Test retrieving purchase history ordered by timestamp."""
        from app.services.purchase_service import get_purchase_history
        
        # Setup mock to return purchases
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = [sample_purchase]
        mock_db_session.execute.return_value = mock_result
        
        result = await get_purchase_history(mock_db_session, limit=20, offset=0)
        
        assert len(result) == 1
        assert result[0].supermarket_id == "SMKT001"
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_purchase_history_with_pagination(self, mock_db_session):
        """Test purchase history with custom limit and offset."""
        from app.services.purchase_service import get_purchase_history
        
        mock_result = MagicMock()
        mock_result.scalars.return_value.all.return_value = []
        mock_db_session.execute.return_value = mock_result
        
        result = await get_purchase_history(mock_db_session, limit=5, offset=10)
        
        assert result == []
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_process_checkout_new_customer(self, mock_db_session, sample_products):
        """Test checkout creates new customer if not exists."""
        from app.schemas.purchase import PurchaseCreate, SupermarketID
        
        # Create mock PurchaseCreate data
        purchase_data = PurchaseCreate(
            supermarket_id=SupermarketID.SMKT001,
            user_id=uuid4(),
            items_list=["Apple", "Banana"]
        )
        
        mock_new_customer = MagicMock()
        mock_new_customer.id = str(purchase_data.user_id)
        
        mock_purchase = MagicMock()
        mock_purchase.items = []
        
        # Mock dependencies to avoid SQLAlchemy mapper issues
        with patch('app.services.purchase_service.get_customer_by_id', new_callable=AsyncMock) as mock_get_customer:
            with patch('app.services.purchase_service.add_customer', new_callable=AsyncMock) as mock_add_customer:
                with patch('app.services.purchase_service.Purchase') as MockPurchase:
                    mock_get_customer.return_value = None
                    mock_add_customer.return_value = mock_new_customer
                    MockPurchase.return_value = mock_purchase
                    
                    # Mock product query to return products
                    mock_result = MagicMock()
                    mock_result.scalars.return_value.all.return_value = sample_products[:2]
                    mock_db_session.execute.return_value = mock_result
                    
                    from app.services.purchase_service import process_checkout
                    result = await process_checkout(mock_db_session, purchase_data)
                    
                    # Verify new customer was created
                    mock_add_customer.assert_called_once()
                    mock_db_session.add.assert_called_once()
                    mock_db_session.commit.assert_called_once()

    @pytest.mark.asyncio
    async def test_process_checkout_existing_customer(self, mock_db_session, sample_customer, sample_products):
        """Test checkout uses existing customer."""
        from app.schemas.purchase import PurchaseCreate, SupermarketID
        
        purchase_data = PurchaseCreate(
            supermarket_id=SupermarketID.SMKT002,
            user_id=uuid4(),
            items_list=["Milk", "Bread"]
        )
        
        mock_purchase = MagicMock()
        mock_purchase.items = []
        
        # Mock dependencies to avoid SQLAlchemy mapper issues
        with patch('app.services.purchase_service.get_customer_by_id', new_callable=AsyncMock) as mock_get_customer:
            with patch('app.services.purchase_service.add_customer', new_callable=AsyncMock) as mock_add_customer:
                with patch('app.services.purchase_service.Purchase') as MockPurchase:
                    mock_get_customer.return_value = sample_customer
                    MockPurchase.return_value = mock_purchase
                    
                    mock_result = MagicMock()
                    mock_result.scalars.return_value.all.return_value = sample_products[2:4]
                    mock_db_session.execute.return_value = mock_result
                    
                    from app.services.purchase_service import process_checkout
                    result = await process_checkout(mock_db_session, purchase_data)
                    
                    # Verify no new customer was created
                    mock_add_customer.assert_not_called()
                    mock_db_session.add.assert_called_once()

    @pytest.mark.asyncio
    async def test_process_checkout_empty_items(self, mock_db_session, sample_customer):
        """Test checkout raises ValueError for empty items list."""
        from app.schemas.purchase import PurchaseCreate, SupermarketID
        
        purchase_data = PurchaseCreate(
            supermarket_id=SupermarketID.SMKT001,
            user_id=uuid4(),
            items_list=[]
        )
        
        with patch('app.services.purchase_service.get_customer_by_id', new_callable=AsyncMock) as mock_get_customer:
            mock_get_customer.return_value = sample_customer
            
            from app.services.purchase_service import process_checkout
            with pytest.raises(ValueError, match="No items in the list"):
                await process_checkout(mock_db_session, purchase_data)

    @pytest.mark.asyncio
    async def test_process_checkout_invalid_items(self, mock_db_session, sample_customer):
        """Test checkout raises ValueError when no valid products found."""
        from app.schemas.purchase import PurchaseCreate, SupermarketID
        
        purchase_data = PurchaseCreate(
            supermarket_id=SupermarketID.SMKT003,
            user_id=uuid4(),
            items_list=["NonExistentProduct"]
        )
        
        with patch('app.services.purchase_service.get_customer_by_id', new_callable=AsyncMock) as mock_get_customer:
            mock_get_customer.return_value = sample_customer
            
            # Mock product query to return empty (no products found)
            mock_result = MagicMock()
            mock_result.scalars.return_value.all.return_value = []
            mock_db_session.execute.return_value = mock_result
            
            from app.services.purchase_service import process_checkout
            with pytest.raises(ValueError, match="Invalid items"):
                await process_checkout(mock_db_session, purchase_data)
