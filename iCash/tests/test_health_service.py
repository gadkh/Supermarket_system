"""
Unit tests for health_service.py
"""
import pytest
from unittest.mock import AsyncMock, MagicMock


class TestHealthService:
    """Test cases for health service functions."""

    @pytest.mark.asyncio
    async def test_is_db_online_success(self, mock_db_session):
        """Test that is_db_online returns True when database is available."""
        from app.services.health_service import is_db_online
        
        # Setup mock to simulate successful DB query
        mock_db_session.execute.return_value = MagicMock()
        
        result = await is_db_online(mock_db_session)
        
        assert result is True
        mock_db_session.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_is_db_online_failure(self, mock_db_session):
        """Test that is_db_online returns False when database fails."""
        from app.services.health_service import is_db_online
        
        # Setup mock to simulate DB connection failure
        mock_db_session.execute.side_effect = Exception("Connection refused")
        
        result = await is_db_online(mock_db_session)
        
        assert result is False
        mock_db_session.execute.assert_called_once()
