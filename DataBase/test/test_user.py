from .utils import *
from router.users import get_db ,get_current_user
from fastapi import status

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_get_user(test_users):
    response = client.get("/user")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['email'] ==  'testuser@gmail.com'
    assert response.json()['username'] ==  'test_user'
    assert response.json()['first_name'] ==  'Test'
    assert response.json()['last_name'] ==  'User'
    assert response.json()['phone_number'] ==  '02020202020'


