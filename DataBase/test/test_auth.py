from .utils import *
from router.auth import get_db ,validate_user,create_access_token,ALGORITHM,SECRET_KEY,get_current_user
from jose import jwt
from datetime import timedelta
import pytest
from fastapi import HTTPException
app.dependency_overrides['get_db'] = override_get_db
def test_correct_user_password(test_users):
    authenticated_user = validate_user('test_user', password='testpass', db=test_users)
    assert authenticated_user is not None
    assert authenticated_user.username == 'test_user'

    non_real_user = validate_user('Jerry', password='testpass', db=test_users)
    assert non_real_user is False

def test_create_access_token(test_users):
    user_name = 'test'
    id = 1
    role ='user'
    expires = timedelta(days=1)

    token  = create_access_token(user_name , id , role ,expires)
    decoded_tokens = jwt.decode(token , SECRET_KEY,algorithms=[ALGORITHM] ,options={'verify_signature' : False})

    assert decoded_tokens['sub'] == user_name
    assert decoded_tokens['id'] == id
    assert decoded_tokens['role'] == role


@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    encode = {'sub': 'testuser', 'id': 1, 'role': 'admin'}
    token = jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    user = await get_current_user(token=token)
    assert user == {'username': 'testuser', 'id': 1, 'role': 'admin'}


@pytest.mark.asyncio
async def test_get_current_user_missing_payload():
    encode = {'role': 'user'}
    token = jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    with pytest.raises(HTTPException) as excinfo:
        await get_current_user(token=token)

    assert excinfo.value.status_code == 401
    assert excinfo.value.detail == 'Could not validate credentials'

