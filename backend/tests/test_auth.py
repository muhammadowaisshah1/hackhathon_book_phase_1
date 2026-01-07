import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, MagicMock
from src.main import app
from src.models.user import User, UserRole

# Create a test client
client = TestClient(app)

# Mock the Better-Auth client
@pytest.fixture
def mock_better_auth():
    mock_auth = MagicMock()
    
    # Mock user data
    mock_user = MagicMock()
    mock_user.id = "test-user-id"
    mock_user.email = "test@example.com"
    mock_user.data = {"role": "student", "background": "Software Developer"}
    
    # Mock auth methods
    mock_auth.create_user = AsyncMock(return_value=mock_user)
    mock_auth.get_user_by_email = AsyncMock(return_value=None)  # User doesn't exist initially
    mock_auth.sign_in_with_email_password = AsyncMock(return_value=MagicMock(success=True, user=mock_user))
    mock_auth.create_session = AsyncMock(return_value="test-jwt-token")
    mock_auth.delete_session = AsyncMock(return_value=True)
    mock_auth.change_password = AsyncMock(return_value=True)
    mock_auth.verify_token = AsyncMock(return_value={
        "id": "test-user-id",
        "email": "test@example.com",
        "role": "student"
    })
    
    return mock_auth

def test_register_user():
    """
    Test user registration endpoint
    """
    # Mock request data
    registration_data = {
        "email": "newuser@example.com",
        "password": "securepassword123",
        "role": "student",
        "background": "Software Developer"
    }
    
    # Make request to register endpoint
    response = client.post("/v1/auth/register", json=registration_data)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert "user" in data
    assert data["user"]["email"] == registration_data["email"]
    assert data["user"]["role"] == registration_data["role"]


def test_login_user():
    """
    Test user login endpoint
    """
    # Mock request data
    login_data = {
        "email": "existinguser@example.com",
        "password": "password123"
    }
    
    # Make request to login endpoint
    response = client.post("/v1/auth/login", json=login_data)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert "user" in data


def test_get_current_user():
    """
    Test getting current user info
    """
    # Make request to get current user info with a mock token
    headers = {"Authorization": "Bearer test-jwt-token"}
    response = client.get("/v1/auth/me", headers=headers)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "email" in data
    assert "role" in data


def test_update_user_info():
    """
    Test updating user information
    """
    # Mock user data to update
    user_data = {
        "id": "test-user-id",
        "email": "updated@example.com",
        "role": "practitioner",
        "background": "Robotics Engineer"
    }
    
    # Make request to update user info with a mock token
    headers = {"Authorization": "Bearer test-jwt-token"}
    response = client.put("/v1/auth/me", json=user_data, headers=headers)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["role"] == user_data["role"]
    assert data["background"] == user_data["background"]


def test_logout_user():
    """
    Test user logout endpoint
    """
    # Make request to logout endpoint with a mock token
    headers = {"Authorization": "Bearer test-jwt-token"}
    response = client.post("/v1/auth/logout", headers=headers)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Successfully logged out"