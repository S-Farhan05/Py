from .utils import *
from router.admin import get_db , get_current_user
from fastapi import status

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_admin_all_todos(test_user):
    response = client.get('/admin')
    assert response.status_code == status.HTTP_200_OK
    assert response.json()==[{
        'title' : 'Creating fake todos',
        'description': 'Making a test todos for testing',
        'priority' : 5,
        'is_completed': True,
        'owner_id' :1,
        'id':1,
    }]

def test_delete_todo(test_user):
    response = client.delete( '/admin/delete_todo/1')
    assert response.status_code == 204
    db = TestSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is None

def test_delete_todo_not_found():
    response = client.delete('/admin/delete_todo/9999')
    assert response.status_code == 404
    assert response.json() == {
        'detail' : 'Todo have not been found'
    }