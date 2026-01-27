"""
Unit tests for auth_service.py

Tests JWT token creation and password hashing logic.
"""
import pytest
from unittest.mock import patch, MagicMock
from datetime import timedelta
from jose import jwt


class TestAuthService:
    """Test cases for authentication service functions."""

    @pytest.fixture(autouse=True)
    def setup_mocks(self, mock_settings):
        """Setup mocks for settings before each test."""
        self.mock_settings = mock_settings

    def test_verify_password_valid(self):
        """Test that verify_password returns True for correct password."""
        # Mock pwd_context to avoid bcrypt version issues
        with patch('app.services.auth_service.pwd_context') as mock_pwd_context:
            mock_pwd_context.verify.return_value = True
            
            from app.services.auth_service import verify_password
            
            result = verify_password("correct_password", "hashed_password")
            
            assert result is True
            mock_pwd_context.verify.assert_called_once_with("correct_password", "hashed_password")

    def test_verify_password_invalid(self):
        """Test that verify_password returns False for wrong password."""
        with patch('app.services.auth_service.pwd_context') as mock_pwd_context:
            mock_pwd_context.verify.return_value = False
            
            from app.services.auth_service import verify_password
            
            result = verify_password("wrong_password", "hashed_password")
            
            assert result is False

    def test_get_password_hash(self):
        """Test that get_password_hash generates a hash."""
        with patch('app.services.auth_service.pwd_context') as mock_pwd_context:
            mock_pwd_context.hash.return_value = "$2b$12$mockedhash"
            
            from app.services.auth_service import get_password_hash
            
            result = get_password_hash("test_password")
            
            # Hash should be returned from the context
            assert result == "$2b$12$mockedhash"
            mock_pwd_context.hash.assert_called_once_with("test_password")

    def test_create_access_token(self, mock_settings):
        """Test access token creation with default expiry."""
        with patch('app.services.auth_service.SECRET_KEY', mock_settings.SECRET_KEY):
            with patch('app.services.auth_service.ALGORITHM', mock_settings.ALGORITHM):
                with patch('app.services.auth_service.ACCESS_TOKEN_EXPIRE_MINUTES', mock_settings.ACCESS_TOKEN_EXPIRE_MINUTES):
                    from app.services.auth_service import create_access_token
                    
                    data = {"sub": "testuser"}
                    token = create_access_token(data)
                    
                    # Token should be a non-empty string
                    assert isinstance(token, str)
                    assert len(token) > 0
                    
                    # Token should be decodable
                    decoded = jwt.decode(
                        token, 
                        mock_settings.SECRET_KEY, 
                        algorithms=[mock_settings.ALGORITHM]
                    )
                    assert decoded["sub"] == "testuser"
                    assert "exp" in decoded

    def test_create_access_token_with_custom_expiry(self, mock_settings):
        """Test access token creation with custom expiry delta."""
        with patch('app.services.auth_service.SECRET_KEY', mock_settings.SECRET_KEY):
            with patch('app.services.auth_service.ALGORITHM', mock_settings.ALGORITHM):
                from app.services.auth_service import create_access_token
                
                data = {"sub": "testuser"}
                custom_expiry = timedelta(hours=24)
                token = create_access_token(data, expires_delta=custom_expiry)
                
                # Token should be decodable
                decoded = jwt.decode(
                    token,
                    mock_settings.SECRET_KEY,
                    algorithms=[mock_settings.ALGORITHM]
                )
                assert decoded["sub"] == "testuser"
                assert "exp" in decoded
