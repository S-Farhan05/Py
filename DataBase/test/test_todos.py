from router.todos import get_db , get_current_user
from fastapi import status 
from .utils import *


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_all_todo(test_user):
    response = client.get("/todos/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [

               { 'title' : 'Creating fake todos',
                'description' : 'Making a test todos for testing',
                'priority' : 5,
                'is_completed' : True,
                'owner_id' : 1,
                'id' : 1}    ]

#Todos/{todos_id}
def test_one_todo(test_user):
    response = client.get("/todos/todos/1")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() =={
                'title' : 'Creating fake todos',
                'description' : 'Making a test todos for testing',
                'priority' : 5,
                'is_completed' : True,
                'owner_id' : 1,
                'id' : 1}  

def test_one_todo_not_found(test_user):
    response = client.get("/todos/todos/90")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {'detail' : 'Todo Not found'}

def test_create_todo(test_user):

    request_body = {
        'title' : 'Creating fake todos',
        'description' : 'Making a test todos for testing',
        'priority' : 5,
        'is_completed' : True,
        'owner_id' : 1
    }

    response = client.post("/todos/create_todo" , json=request_body)
    assert response.status_code == status.HTTP_201_CREATED

    db = TestSessionLocal()
    model = db.query(Todos).filter(Todos.id==2).first()
    assert model.title== request_body.get('title')
    assert model.description== request_body.get('description')
    assert model.priority== request_body.get('priority')
    assert model.is_completed== request_body.get('is_completed')


def test_todo_update(test_user):
    request_body = {
            'title' : 'Changing the title',
            'description' : 'Making a test todos for testing',
            'priority' : 5,
            'is_completed' : True,
            'owner_id' : 1
    }
    response = client.put('/todos/todos/1' ,json=request_body)
    assert response.status_code == 204
    db = TestSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model.title == 'Changing the title'


def test_todo_update_not_found(test_user):
    request_body = {
        'title' : 'Changing test user',
        'description':'Compleete the testing',
        'priority' : 5,
        'is_completed' : True,
        'owner_id' : 1,
    }

    response = client.put('/todos/999' , json=request_body)
    assert response.status_code == 404


def test_todo_delete(test_user):
    response = client.delete('/todos/todos/1')
    assert response.status_code == 204
    db = TestSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is None

def test_todo_delete_not_found():
    response = client.delete('/todos/todos/999')
    assert response.status_code == 404
    assert response.json() == {'detail' : 'Id not found'}