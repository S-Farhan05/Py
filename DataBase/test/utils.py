from sqlalchemy import create_engine ,text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool , StaticPool
from database import Base
from main import app
from fastapi.testclient import TestClient
import pytest
from models import Todos,Users
from router.auth import bcrypt_context

# SQL_ALCHEMY_DATABASE_URL = 'postgresql://postgres:admin@localhost/TestTodoApplicationDatabase'

# engine = create_engine(url=SQL_ALCHEMY_DATABASE_URL ,poolclass=QueuePool)
SQL_ALCHEMY_DATABASE_URL = 'sqlite:///./testtodoapp.db'
engine = create_engine(url=SQL_ALCHEMY_DATABASE_URL,connect_args={'check_same_thread':False} ,poolclass=StaticPool)

TestSessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base.metadata.create_all(bind=engine)

async def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()

def override_get_current_user():
    return {'username':'Hello' , 'id' : 1 , 'role':'admin'}

client = TestClient(app)

@pytest.fixture()
def test_user():

    todos = Todos(
        title = 'Creating fake todos',
        description = 'Making a test todos for testing',
        priority  = 5,
        is_completed = True,
        owner_id = 1
    
    )
    db = TestSessionLocal()
    db.add(todos)
    db.commit()
    yield todos

    with engine.connect() as connection:
        connection.execute(text('DELETE FROM todos'))
        connection.commit()


@pytest.fixture()
def test_users():
    users = Users(
        email = 'testuser@gmail.com',
        username = 'test_user',
        first_name = 'Test',
        last_name = 'User',
        hashed_password = bcrypt_context.hash("testpass"),
        is_active = True,
        role = 'admin',
        phone_number = '02020202020'
    )
    db=TestSessionLocal()
    db.add(users)
    db.commit()
    yield db
    with engine.connect() as connection:
        connection.execute(text('DELETE FROM users'))
        connection.commit()

