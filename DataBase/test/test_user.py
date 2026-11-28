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


def test_user_password_change(test_users):
    response = client.put('/user/password',json={"password":"testpass" , "new_password":"newtestpass"})
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_user_password_change_incorrect(test_users):
    response = client.put('/user/password',json={"password":"testpasss" , "new_password":"newtestpass"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail" : "Cant change password"}

def test_update_phone_number(test_users):
    # use json as taking from body , while can also by params
    response = client.put('/user/update/phone', json={'phone_number' : '22222222222'})
    assert response.status_code == status.HTTP_204_NO_CONTENT