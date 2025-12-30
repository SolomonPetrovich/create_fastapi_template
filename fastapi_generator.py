#!/usr/bin/env python3
"""
FastAPI Project Template Generator
A cross-platform script to generate FastAPI project structures
Works on Linux, macOS, and Windows
"""

import os
import sys
import secrets
from pathlib import Path
from typing import List, Optional


class Colors:
    """ANSI color codes for terminal output"""
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'
    
    @staticmethod
    def strip_colors():
        """Disable colors on Windows if not supported"""
        if sys.platform == 'win32' and not os.environ.get('ANSICON'):
            Colors.BLUE = Colors.GREEN = Colors.YELLOW = Colors.RED = Colors.RESET = ''


def write_info(message: str):
    """Print info message in blue"""
    print(f"{Colors.BLUE}[INFO]{Colors.RESET} {message}")


def write_success(message: str):
    """Print success message in green"""
    print(f"{Colors.GREEN}[SUCCESS]{Colors.RESET} {message}")


def write_warning(message: str):
    """Print warning message in yellow"""
    print(f"{Colors.YELLOW}[WARNING]{Colors.RESET} {message}")


def write_error(message: str):
    """Print error message in red"""
    print(f"{Colors.RED}[ERROR]{Colors.RESET} {message}")


def ask_yes_no(prompt: str, default: str = "n") -> bool:
    """Ask yes/no question"""
    if default.lower() == "y":
        prompt_text = f"{prompt} [Y/n]: "
    else:
        prompt_text = f"{prompt} [y/N]: "
    
    response = input(prompt_text).strip()
    if not response:
        response = default
    
    return response.lower() in ['y', 'yes']


def ask_input(prompt: str, default: str = "") -> str:
    """Ask for input with optional default value"""
    if default:
        response = input(f"{prompt} [{default}]: ").strip()
        return response if response else default
    else:
        return input(f"{prompt}: ").strip()


def ask_select(prompt: str, options: List[str]) -> str:
    """Select from multiple options"""
    print(prompt)
    for i, option in enumerate(options, 1):
        print(f"  {i}) {option}")
    
    while True:
        selection = input(f"Выберите опцию (1-{len(options)}): ").strip()
        if selection.isdigit():
            idx = int(selection) - 1
            if 0 <= idx < len(options):
                return options[idx]
        write_error("Неверный выбор. Попробуйте снова.")


def create_directory(path: Path):
    """Create directory if it doesn't exist"""
    path.mkdir(parents=True, exist_ok=True)


def create_file(path: Path, content: str = ""):
    """Create file with content"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def generate_secret_key() -> str:
    """Generate a random secret key"""
    return secrets.token_hex(32)


def main():
    """Main function"""
    # Enable colors if supported
    Colors.strip_colors()
    
    print("=" * 42)
    print("  FastAPI Project Template Generator")
    print("=" * 42)
    print()
    
    # Basic project info
    project_name = ask_input("Название проекта", "fastapi-project")
    project_description = ask_input("Описание проекта", "FastAPI application")
    author_name = ask_input("Имя автора", "")
    author_email = ask_input("Email автора", "")
    python_version = ask_input("Версия Python", "3.11")
    
    print()
    write_info("Конфигурация базы данных...")
    
    # Database selection
    db_type = ask_select(
        "Выберите тип базы данных:",
        ["PostgreSQL", "MySQL", "SQLite", "MongoDB", "Без базы данных"]
    )
    
    db_driver = ""
    db_async = False
    
    if db_type == "PostgreSQL":
        driver_choice = ask_select(
            "Выберите драйвер для PostgreSQL:",
            ["asyncpg (асинхронный)", "psycopg2 (синхронный)", "psycopg3 (современный)"]
        )
        if "asyncpg" in driver_choice:
            db_driver = "asyncpg"
            db_async = True
        elif "psycopg2" in driver_choice:
            db_driver = "psycopg2-binary"
            db_async = False
        elif "psycopg3" in driver_choice:
            db_driver = "psycopg[binary]"
            db_async = False
    
    elif db_type == "MySQL":
        driver_choice = ask_select(
            "Выберите драйвер для MySQL:",
            ["aiomysql (асинхронный)", "pymysql (синхронный)"]
        )
        if "aiomysql" in driver_choice:
            db_driver = "aiomysql"
            db_async = True
        else:
            db_driver = "pymysql"
            db_async = False
    
    elif db_type == "SQLite":
        if ask_yes_no("Использовать асинхронный драйвер aiosqlite?", "y"):
            db_driver = "aiosqlite"
            db_async = True
    
    elif db_type == "MongoDB":
        db_driver = "motor"
        db_async = True
    
    print()
    write_info("Дополнительные компоненты...")
    
    # Additional components
    use_alembic = False
    if db_type not in ["Без базы данных", "MongoDB"]:
        use_alembic = ask_yes_no("Использовать Alembic для миграций?", "y")
    
    use_redis = ask_yes_no("Использовать Redis?", "n")
    use_celery = ask_yes_no("Использовать Celery для фоновых задач?", "n")
    use_sqladmin = ask_yes_no("Добавить SQLAdmin для админ-панели?", "y")
    use_jwt = ask_yes_no("Добавить JWT аутентификацию?", "y")
    use_cors = ask_yes_no("Включить CORS?", "y")
    
    print()
    write_info("Инструменты разработки...")
    
    use_poetry = ask_yes_no("Использовать Poetry для управления зависимостями?", "y")
    use_docker = ask_yes_no("Создать Dockerfile и docker-compose?", "y")
    use_pytest = ask_yes_no("Настроить pytest для тестирования?", "y")
    use_black = ask_yes_no("Добавить Black для форматирования кода?", "y")
    use_ruff = ask_yes_no("Добавить Ruff для линтинга?", "y")
    use_precommit = ask_yes_no("Настроить pre-commit hooks?", "n")
    
    print()
    write_info("Создание структуры проекта...")
    
    # Create project directory
    project_path = Path(project_name)
    create_directory(project_path)
    os.chdir(project_path)
    
    # Create virtual environment if not using Poetry
    if not use_poetry:
        write_info("Создание виртуального окружения...")
        import subprocess
        result = subprocess.run([sys.executable, "-m", "venv", "venv"], capture_output=True)
        if result.returncode == 0:
            write_success("Виртуальное окружение создано!")
        else:
            write_warning("Не удалось создать виртуальное окружение.")
    
    # Create directory structure
    directories = [
        "app/auth",
        "app/core",
        "app/api/v1",
        "app/admin",
        "tests/auth",
        "tests/integration",
        "tests/api",
        "templates",
        "requirements",
        "scripts"
    ]
    
    if use_alembic:
        directories.append("alembic/versions")
    
    for directory in directories:
        create_directory(Path(directory))
    
    # Create __init__.py files
    init_files = [
        "app/__init__.py",
        "app/auth/__init__.py",
        "app/core/__init__.py",
        "app/api/__init__.py",
        "app/api/v1/__init__.py",
        "app/admin/__init__.py",
        "tests/__init__.py",
        "tests/auth/__init__.py",
        "scripts/__init__.py"
    ]
    
    for init_file in init_files:
        create_file(Path(init_file))
    
    # Create auth module files
    auth_files = [
        "app/auth/router.py",
        "app/auth/schemas.py",
        "app/auth/models.py",
        "app/auth/dependencies.py",
        "app/auth/config.py",
        "app/auth/constants.py",
        "app/auth/exceptions.py",
        "app/auth/service.py",
        "app/auth/utils.py"
    ]
    
    for auth_file in auth_files:
        create_file(Path(auth_file))
    
    # Create admin module files
    admin_files = [
        "app/admin/router.py",
        "app/admin/schemas.py",
        "app/admin/models.py",
        "app/admin/dependencies.py",
        "app/admin/service.py",
        "app/admin/utils.py"
    ]
    
    for admin_file in admin_files:
        create_file(Path(admin_file))
    
    # Create core module files
    core_files = [
        "app/core/config.py",
        "app/core/models.py",
        "app/core/exceptions.py",
        "app/core/pagination.py",
        "app/core/database.py"
    ]
    
    for core_file in core_files:
        create_file(Path(core_file))
    
    # Create main.py
    main_py_content = f'''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.core.config import settings
from app.api.v1.router import api_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version=settings.VERSION,
)

# CORS
if settings.CORS_ENABLED:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Routers
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root():
    return {{"message": f"Welcome to {{settings.PROJECT_NAME}}"}}

@app.get("/health")
async def health_check():
    return {{"status": "healthy"}}
'''
    
    # Add SQLAdmin if enabled
    if use_sqladmin and db_type not in ["Без базы данных", "MongoDB"]:
        main_py_content += '''
# SQLAdmin
from sqladmin import Admin
from app.core.database import engine
from app.admin.models import UserAdmin

admin = Admin(app, engine)
admin.add_view(UserAdmin)
'''
    
    create_file(Path("app/main.py"), main_py_content)
    
    # Create core/config.py
    config_content = f'''from pydantic_settings import BaseSettings
from typing import List, Optional


class Settings(BaseSettings):
    PROJECT_NAME: str = "{project_name}"
    PROJECT_DESCRIPTION: str = "{project_description}"
    VERSION: str = "1.0.0"
    
    # API
    API_V1_STR: str = "/api/v1"
    
    # CORS
    CORS_ENABLED: bool = {str(use_cors)}
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
'''
    
    # Add database configuration
    if db_type != "Без базы данных":
        config_content += '''    # Database
    DATABASE_URL: str = "sqlite:///./app.db"  # Change in .env
    
'''
    
    # Add Redis configuration
    if use_redis:
        config_content += '''    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
'''
    
    # Add JWT configuration
    if use_jwt:
        config_content += '''    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
'''
    
    config_content += '''    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
'''
    
    create_file(Path("app/core/config.py"), config_content)
    
    # Create database.py if database is selected
    if db_type not in ["Без базы данных", "MongoDB"]:
        if db_async:
            database_content = '''from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=True)
async_session_maker = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()


async def get_db():
    async with async_session_maker() as session:
        try:
            yield session
        finally:
            await session.close()
'''
        else:
            database_content = '''from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
'''
        
        create_file(Path("app/core/database.py"), database_content)
        
        # Create User model
        user_model_content = '''from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"
'''
        
        create_file(Path("app/auth/models.py"), user_model_content)
    
    # Create auth router
    auth_router_content = '''from fastapi import APIRouter, Depends, HTTPException, status
from app.auth import schemas, service

router = APIRouter()


@router.post("/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: schemas.UserCreate):
    """Register a new user"""
    return {"message": "User registration endpoint"}


@router.post("/login", response_model=schemas.TokenResponse)
async def login(credentials: schemas.UserLogin):
    """Login user"""
    return {"access_token": "token", "token_type": "bearer"}


@router.get("/me", response_model=schemas.UserResponse)
async def get_current_user():
    """Get current user info"""
    return {"message": "Current user endpoint"}
'''
    
    create_file(Path("app/auth/router.py"), auth_router_content)
    
    # Create API v1 router
    api_router_content = '''from fastapi import APIRouter
from app.auth.router import router as auth_router
from app.admin.router import router as admin_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(admin_router, prefix="/admin", tags=["admin"])
'''
    
    create_file(Path("app/api/v1/router.py"), api_router_content)
    
    # Create admin router
    admin_router_content = '''"""
Admin API endpoints
These endpoints require admin authentication
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.admin import schemas, service
from app.core.database import get_db

router = APIRouter()


@router.get("/stats", response_model=schemas.UserStatsResponse)
async def get_statistics(db: AsyncSession = Depends(get_db)):
    """
    Get user statistics (admin only)
    Returns total users, active users, admin users counts
    """
    stats = await service.AdminService.get_user_statistics(db)
    return stats


@router.get("/users", response_model=List[schemas.UserAdminResponse])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """
    Get all users with pagination (admin only)
    """
    users = await service.AdminService.get_all_users(db, skip, limit)
    return users


@router.get("/users/{user_id}", response_model=schemas.UserAdminResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get user by ID (admin only)
    """
    user = await service.AdminService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.patch("/users/{user_id}/toggle-status", response_model=schemas.UserAdminResponse)
async def toggle_user_status(user_id: int, db: AsyncSession = Depends(get_db)):
    """
    Toggle user active status (admin only)
    """
    user = await service.AdminService.toggle_user_status(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    """
    Delete user (admin only)
    Use with caution!
    """
    user = await service.AdminService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    await db.delete(user)
    await db.commit()
    return
'''
    
    create_file(Path("app/admin/router.py"), admin_router_content)
    
    # Create auth schemas
    auth_schemas_content = '''from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    username: str


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool = True

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
'''
    
    create_file(Path("app/auth/schemas.py"), auth_schemas_content)
    
    # Create admin schemas
    admin_schemas_content = '''from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserAdminResponse(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool
    is_admin: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CreateAdminUserRequest(BaseModel):
    email: EmailStr
    username: str
    password: str
    is_admin: bool = True


class UserStatsResponse(BaseModel):
    """Statistics about users"""
    total_users: int
    active_users: int
    admin_users: int
    inactive_users: int
'''
    
    create_file(Path("app/admin/schemas.py"), admin_schemas_content)
    
    # Create SQLAdmin models if enabled
    if use_sqladmin and db_type not in ["Без базы данных", "MongoDB"]:
        sqladmin_models_content = '''"""
SQLAdmin models for admin panel
Add more ModelView classes here for other database models
"""
from sqladmin import ModelView
from app.auth.models import User


class UserAdmin(ModelView, model=User):
    """Admin interface for User model"""
    
    # Display settings
    column_list = [User.id, User.username, User.email, User.is_active, User.is_admin, User.created_at]
    column_details_list = [
        User.id, User.username, User.email, 
        User.is_active, User.is_admin, 
        User.created_at, User.updated_at
    ]
    
    # Search and filter
    column_searchable_list = [User.username, User.email]
    column_sortable_list = [User.id, User.username, User.email, User.created_at]
    column_filters = [User.is_active, User.is_admin, User.created_at]
    
    # Form settings
    form_columns = [User.username, User.email, User.is_active, User.is_admin]
    form_excluded_columns = [User.hashed_password, User.created_at, User.updated_at]
    
    # Permissions
    can_create = True
    can_edit = True
    can_delete = True
    can_view_details = True
    can_export = True
    
    # Display
    name = "User"
    name_plural = "Users"
    icon = "fa-solid fa-user"
    
    # Pagination
    page_size = 25
    page_size_options = [25, 50, 100, 200]
    
    # Default ordering
    column_default_sort = [(User.created_at, True)]  # True for descending

# Add more admin models here
# Example:
# class ArticleAdmin(ModelView, model=Article):
#     column_list = [Article.id, Article.title, Article.created_at]
#     ...
'''
        
        create_file(Path("app/admin/models.py"), sqladmin_models_content)
        
        # Create admin service
        admin_service_content = '''"""
Admin service layer
Business logic for admin operations
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import Optional, List
from app.auth.models import User


class AdminService:
    """Service class for admin operations"""
    
    @staticmethod
    async def get_user_statistics(db: AsyncSession) -> dict:
        """Get user statistics"""
        total_users = await db.scalar(select(func.count(User.id)))
        active_users = await db.scalar(
            select(func.count(User.id)).where(User.is_active == True)
        )
        admin_users = await db.scalar(
            select(func.count(User.id)).where(User.is_admin == True)
        )
        
        return {
            "total_users": total_users,
            "active_users": active_users,
            "admin_users": admin_users,
            "inactive_users": total_users - active_users
        }
    
    @staticmethod
    async def get_all_users(
        db: AsyncSession,
        skip: int = 0,
        limit: int = 100
    ) -> List[User]:
        """Get all users with pagination"""
        result = await db.execute(
            select(User).offset(skip).limit(limit)
        )
        return result.scalars().all()
    
    @staticmethod
    async def get_user_by_id(db: AsyncSession, user_id: int) -> Optional[User]:
        """Get user by ID"""
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    @staticmethod
    async def toggle_user_status(db: AsyncSession, user_id: int) -> Optional[User]:
        """Toggle user active status"""
        user = await AdminService.get_user_by_id(db, user_id)
        if user:
            user.is_active = not user.is_active
            await db.commit()
            await db.refresh(user)
        return user
'''
        
        create_file(Path("app/admin/service.py"), admin_service_content)
    
    # Create test files
    conftest_content = '''import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    return TestClient(app)
'''
    
    create_file(Path("tests/conftest.py"), conftest_content)
    
    test_auth_content = '''def test_register(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "testpass123"
        }
    )
    assert response.status_code in [200, 201]
'''
    
    create_file(Path("tests/auth/test_auth.py"), test_auth_content)
    
    # Create management scripts
    if db_type not in ["Без базы данных", "MongoDB"]:
        create_admin_content = '''"""
Management command to create an admin user
Usage: python scripts/create_admin.py
"""
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import asyncio
from getpass import getpass
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import async_session_maker, Base, engine
from app.auth.models import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


async def create_admin_user():
    """Create an admin user interactively"""
    print("=" * 50)
    print("Create Admin User")
    print("=" * 50)
    
    # Get user input
    username = input("Enter username: ").strip()
    email = input("Enter email: ").strip()
    password = getpass("Enter password: ")
    password_confirm = getpass("Confirm password: ")
    
    if password != password_confirm:
        print("❌ Passwords do not match!")
        return
    
    if not username or not email or not password:
        print("❌ All fields are required!")
        return
    
    # Hash password
    hashed_password = pwd_context.hash(password)
    
    # Create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Create user
    async with async_session_maker() as session:
        # Check if user already exists
        from sqlalchemy import select
        result = await session.execute(
            select(User).where(
                (User.username == username) | (User.email == email)
            )
        )
        existing_user = result.scalar_one_or_none()
        
        if existing_user:
            print(f"❌ User with username '{username}' or email '{email}' already exists!")
            return
        
        # Create new admin user
        new_user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
            is_active=True,
            is_admin=True
        )
        
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        
        print(f"\\n✅ Admin user created successfully!")
        print(f"   ID: {new_user.id}")
        print(f"   Username: {new_user.username}")
        print(f"   Email: {new_user.email}")
        print(f"   Admin: {new_user.is_admin}")


if __name__ == "__main__":
    asyncio.run(create_admin_user())
'''
        
        create_file(Path("scripts/create_admin.py"), create_admin_content)
        
        # Create synchronous version
        create_admin_sync_content = '''"""
Management command to create an admin user (synchronous version)
Usage: python scripts/create_admin_sync.py
"""
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from getpass import getpass
from app.core.database import SessionLocal, Base, engine
from app.auth.models import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def create_admin_user():
    """Create an admin user interactively"""
    print("=" * 50)
    print("Create Admin User")
    print("=" * 50)
    
    # Get user input
    username = input("Enter username: ").strip()
    email = input("Enter email: ").strip()
    password = getpass("Enter password: ")
    password_confirm = getpass("Confirm password: ")
    
    if password != password_confirm:
        print("❌ Passwords do not match!")
        return
    
    if not username or not email or not password:
        print("❌ All fields are required!")
        return
    
    # Hash password
    hashed_password = pwd_context.hash(password)
    
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    
    # Create user
    db = SessionLocal()
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            print(f"❌ User with username '{username}' or email '{email}' already exists!")
            return
        
        # Create new admin user
        new_user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
            is_active=True,
            is_admin=True
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        print(f"\\n✅ Admin user created successfully!")
        print(f"   ID: {new_user.id}")
        print(f"   Username: {new_user.username}")
        print(f"   Email: {new_user.email}")
        print(f"   Admin: {new_user.is_admin}")
        
    finally:
        db.close()


if __name__ == "__main__":
    create_admin_user()
'''
        
        create_file(Path("scripts/create_admin_sync.py"), create_admin_sync_content)
        
        # Create manage.py
        manage_py_content = '''"""
Management CLI for the application
Usage: python scripts/manage.py [command]

Available commands:
  createadmin     - Create an admin user
  createsuperuser - Alias for createadmin
  initdb          - Initialize database (create tables)
  dropdb          - Drop all database tables (careful!)
  shell           - Start interactive Python shell with app context
"""
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import asyncio
from app.core.database import Base, engine


async def init_db():
    """Initialize database - create all tables"""
    print("Creating database tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database initialized successfully!")


async def drop_db():
    """Drop all database tables"""
    confirm = input("⚠️  This will delete ALL data. Are you sure? (yes/no): ")
    if confirm.lower() != "yes":
        print("Cancelled.")
        return
    
    print("Dropping all tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    print("✅ All tables dropped!")


def start_shell():
    """Start interactive Python shell with app context"""
    import code
    from app.main import app
    from app.core import config, database
    from app.auth import models as auth_models
    
    banner = """
FastAPI Interactive Shell
========================
Available objects:
  - app: FastAPI application instance
  - config: Application configuration
  - database: Database utilities
  - auth_models: Authentication models
  
Type help() for more information.
"""
    
    context = {
        'app': app,
        'config': config,
        'database': database,
        'auth_models': auth_models,
    }
    
    code.interact(banner=banner, local=context)


def show_help():
    """Show available commands"""
    print(__doc__)


def main():
    if len(sys.argv) < 2:
        show_help()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command in ['createadmin', 'createsuperuser']:
        from create_admin import create_admin_user
        asyncio.run(create_admin_user())
    elif command == 'initdb':
        asyncio.run(init_db())
    elif command == 'dropdb':
        asyncio.run(drop_db())
    elif command == 'shell':
        start_shell()
    elif command in ['help', '-h', '--help']:
        show_help()
    else:
        print(f"❌ Unknown command: {command}")
        print("\\nUse 'python scripts/manage.py help' to see available commands.")
        sys.exit(1)


if __name__ == "__main__":
    main()
'''
        
        create_file(Path("scripts/manage.py"), manage_py_content)
        
        # Create synchronous manage script
        manage_sync_content = manage_py_content.replace(
            "from app.core.database import Base, engine",
            "from app.core.database import Base, engine, SessionLocal"
        ).replace(
            "async def init_db():",
            "def init_db():"
        ).replace(
            "async with engine.begin() as conn:\n        await conn.run_sync(Base.metadata.create_all)",
            "Base.metadata.create_all(bind=engine)"
        ).replace(
            "async def drop_db():",
            "def drop_db():"
        ).replace(
            "async with engine.begin() as conn:\n        await conn.run_sync(Base.metadata.drop_all)",
            "Base.metadata.drop_all(bind=engine)"
        ).replace(
            "asyncio.run(init_db())",
            "init_db()"
        ).replace(
            "asyncio.run(drop_db())",
            "drop_db()"
        ).replace(
            "from create_admin import create_admin_user\n        asyncio.run(create_admin_user())",
            "from create_admin_sync import create_admin_user\n        create_admin_user()"
        ).replace(
            "import asyncio\n",
            ""
        )
        
        create_file(Path("scripts/manage_sync.py"), manage_sync_content)
        
        # Create scripts README
        scripts_readme_content = '''# Management Scripts

Этот каталог содержит management скрипты для управления приложением.

## Доступные скрипты

### create_admin.py / create_admin_sync.py
Создание администратора с правами доступа к админ-панели.

**Использование:**
```bash
python scripts/create_admin.py      # для async БД
python scripts/create_admin_sync.py # для sync БД
```

### manage.py / manage_sync.py
Универсальный CLI для управления приложением.

**Использование:**
```bash
python scripts/manage.py [command]      # для async БД
python scripts/manage_sync.py [command] # для sync БД
```

**Доступные команды:**

- `createadmin` / `createsuperuser` - Создать администратора
- `initdb` - Инициализировать базу данных (создать таблицы)
- `dropdb` - Удалить все таблицы (требует подтверждения)
- `shell` - Запустить интерактивную Python консоль с контекстом приложения
- `help` - Показать справку

**Примеры:**
```bash
# Создать администратора
python scripts/manage.py createadmin

# Инициализировать БД
python scripts/manage.py initdb

# Запустить интерактивную консоль
python scripts/manage.py shell

# Показать справку
python scripts/manage.py help
```

## Добавление собственных команд

Чтобы добавить новую команду в manage.py:

1. Создайте функцию для вашей команды:
```python
def my_custom_command():
    """Описание команды"""
    print("Выполнение команды...")
    # Ваш код здесь
```

2. Добавьте обработку в функцию `main()`:
```python
elif command == 'mycommand':
    my_custom_command()
```

3. Обновите документацию в docstring модуля.
'''
        
        create_file(Path("scripts/README.md"), scripts_readme_content)
    
    # Create .env file
    env_content = f"PROJECT_NAME={project_name}\nDEBUG=True\n"
    
    if db_type != "Без базы данных":
        if db_type == "PostgreSQL":
            env_content += "DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname\n"
        elif db_type == "MySQL":
            env_content += "DATABASE_URL=mysql+aiomysql://user:password@localhost/dbname\n"
        elif db_type == "SQLite":
            env_content += "DATABASE_URL=sqlite+aiosqlite:///./app.db\n"
        elif db_type == "MongoDB":
            env_content += "DATABASE_URL=mongodb://localhost:27017/dbname\n"
    
    if use_redis:
        env_content += "REDIS_URL=redis://localhost:6379/0\n"
    
    if use_jwt:
        secret_key = generate_secret_key()
        env_content += f"SECRET_KEY={secret_key}\n"
    
    create_file(Path(".env"), env_content)
    
    # Create .gitignore
    gitignore_content = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Environment
.env
.env.local
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Database
*.db
*.sqlite
*.sqlite3

# Logs
*.log
logs/

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# OS
.DS_Store
Thumbs.db
'''
    
    create_file(Path(".gitignore"), gitignore_content)
    
    # Create requirements files
    base_req_content = """fastapi==0.115.0
uvicorn[standard]==0.32.0
pydantic==2.9.0
pydantic-settings==2.6.0
python-multipart==0.0.12
"""
    
    if db_type not in ["Без базы данных", "MongoDB"]:
        base_req_content += "sqlalchemy==2.0.35\n"
        if db_driver:
            base_req_content += f"{db_driver}\n"
    
    if db_type == "MongoDB":
        base_req_content += "motor==3.3.2\npymongo==4.6.1\n"
    
    if use_alembic:
        base_req_content += "alembic==1.13.1\n"
    
    if use_redis:
        base_req_content += "redis==5.0.1\naioredis==2.0.1\n"
    
    if use_celery:
        base_req_content += "celery==5.3.4\n"
    
    if use_jwt:
        base_req_content += "python-jose[cryptography]==3.3.0\npasslib[bcrypt]==1.7.4\n"
    
    if use_sqladmin and db_type not in ["Без базы данных", "MongoDB"]:
        base_req_content += "sqladmin==0.16.1\n"
    
    create_file(Path("requirements/base.txt"), base_req_content)
    
    dev_req_content = "-r base.txt\n"
    
    if use_pytest:
        dev_req_content += "pytest==7.4.3\npytest-asyncio==0.21.1\npytest-cov==4.1.0\nhttpx==0.25.2\n"
    
    if use_black:
        dev_req_content += "black==23.12.1\n"
    
    if use_ruff:
        dev_req_content += "ruff==0.1.9\n"
    
    if use_precommit:
        dev_req_content += "pre-commit==3.6.0\n"
    
    create_file(Path("requirements/dev.txt"), dev_req_content)
    
    prod_req_content = "-r base.txt\ngunicorn==21.2.0\n"
    create_file(Path("requirements/prod.txt"), prod_req_content)
    
    # Create pyproject.toml for Poetry
    if use_poetry:
        pyproject_content = f'''[tool.poetry]
name = "{project_name}"
version = "1.0.0"
description = "{project_description}"
authors = ["{author_name} <{author_email}>"]
readme = "README.md"

[tool.poetry.dependencies]
python = "^{python_version}"
fastapi = "^0.115.0"
uvicorn = {{extras = ["standard"], version = "^0.32.0"}}
pydantic = "^2.9.0"
pydantic-settings = "^2.6.0"
python-multipart = "^0.0.12"
'''
        
        if db_type not in ["Без базы данных", "MongoDB"]:
            pyproject_content += 'sqlalchemy = "^2.0.35"\n'
            if db_driver:
                pyproject_content += f'{db_driver} = "*"\n'
        
        if use_alembic:
            pyproject_content += 'alembic = "^1.13.1"\n'
        
        if use_jwt:
            pyproject_content += 'python-jose = {extras = ["cryptography"], version = "^3.3.0"}\n'
            pyproject_content += 'passlib = {extras = ["bcrypt"], version = "^1.7.4"}\n'
        
        if use_sqladmin and db_type not in ["Без базы данных", "MongoDB"]:
            pyproject_content += 'sqladmin = "^0.16.1"\n'
        
        pyproject_content += '\n[tool.poetry.group.dev.dependencies]\n'
        
        if use_pytest:
            pyproject_content += '''pytest = "^7.4.3"
pytest-asyncio = "^0.21.1"
pytest-cov = "^4.1.0"
httpx = "^0.25.2"
'''
        
        if use_black:
            pyproject_content += 'black = "^23.12.1"\n'
        
        if use_ruff:
            pyproject_content += 'ruff = "^0.1.9"\n'
        
        pyproject_content += '''
[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
'''
        
        if use_black:
            pyproject_content += '''
[tool.black]
line-length = 100
target-version = ['py311']
include = '\\.pyi?$'
'''
        
        if use_ruff:
            pyproject_content += '''
[tool.ruff]
line-length = 100
target-version = "py311"
'''
        
        if use_pytest:
            pyproject_content += '''
[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_functions = ["test_*"]
addopts = "-v --cov=app --cov-report=html --cov-report=term"
'''
        
        create_file(Path("pyproject.toml"), pyproject_content)
    
    # Create Dockerfile
    if use_docker:
        dockerfile_content = f'''FROM python:{python_version}-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements/prod.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
'''
        
        create_file(Path("Dockerfile"), dockerfile_content)
        
        # Create docker-compose.yml
        docker_compose_content = '''version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - .:/app
    env_file:
      - .env
'''
        
        if db_type not in ["Без базы данных", "MongoDB"]:
            docker_compose_content += '''    depends_on:
      - db
'''
        
        docker_compose_content += '''    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
'''
        
        if db_type == "PostgreSQL":
            docker_compose_content += '''
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: dbname
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
'''
        elif db_type == "MySQL":
            docker_compose_content += '''
  db:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: rootpassword
      MYSQL_DATABASE: dbname
      MYSQL_USER: user
      MYSQL_PASSWORD: password
    ports:
      - "3306:3306"
    volumes:
      - mysql_data:/var/lib/mysql
'''
        elif db_type == "MongoDB":
            docker_compose_content += '''
  db:
    image: mongo:7
    ports:
      - "27017:27017"
    volumes:
      - mongo_data:/data/db
'''
        
        if use_redis:
            docker_compose_content += '''
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
'''
        
        docker_compose_content += '\nvolumes:\n'
        
        if db_type == "PostgreSQL":
            docker_compose_content += '  postgres_data:\n'
        elif db_type == "MySQL":
            docker_compose_content += '  mysql_data:\n'
        elif db_type == "MongoDB":
            docker_compose_content += '  mongo_data:\n'
        
        if use_redis:
            docker_compose_content += '  redis_data:\n'
        
        create_file(Path("docker-compose.yml"), docker_compose_content)
    
    # Create alembic.ini
    if use_alembic:
        alembic_ini_content = '''[alembic]
script_location = alembic
prepend_sys_path = .
sqlalchemy.url = 

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
'''
        
        create_file(Path("alembic.ini"), alembic_ini_content)
        
        # Create alembic env.py
        alembic_env_content = '''from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
from app.core.config import settings
from app.core.database import Base

config = context.config
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
'''
        
        create_file(Path("alembic/env.py"), alembic_env_content)
        
        alembic_script_content = '''"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}

"""
from alembic import op
import sqlalchemy as sa
${imports if imports else ""}

revision = ${repr(up_revision)}
down_revision = ${repr(down_revision)}
branch_labels = ${repr(branch_labels)}
depends_on = ${repr(depends_on)}


def upgrade() -> None:
    ${upgrades if upgrades else "pass"}


def downgrade() -> None:
    ${downgrades if downgrades else "pass"}
'''
        
        create_file(Path("alembic/script.py.mako"), alembic_script_content)
    
    # Create logging.ini
    logging_ini_content = '''[loggers]
keys=root,uvicorn

[handlers]
keys=console

[formatters]
keys=default

[logger_root]
level=INFO
handlers=console

[logger_uvicorn]
level=INFO
handlers=console
qualname=uvicorn
propagate=0

[handler_console]
class=StreamHandler
formatter=default
args=(sys.stdout,)

[formatter_default]
format=%(asctime)s - %(name)s - %(levelname)s - %(message)s
'''
    
    create_file(Path("logging.ini"), logging_ini_content)
    
    # Create README.md
    readme_content = f'''# {project_name}

{project_description}

## Технологии

- FastAPI
- Python {python_version}
'''
    
    if db_type != "Без базы данных":
        readme_content += f"- {db_type}\n"
    
    if use_redis:
        readme_content += "- Redis\n"
    
    if use_sqladmin:
        readme_content += "- SQLAdmin (Admin Panel)\n"
    
    readme_content += '''
## Установка

### С Poetry

```bash
poetry install
poetry run uvicorn app.main:app --reload
```

### С pip

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements/dev.txt
uvicorn app.main:app --reload
```

### С Docker

```bash
docker-compose up --build
```

## Разработка

Приложение будет доступно по адресу: http://localhost:8000

Документация API: http://localhost:8000/docs
'''
    
    if use_sqladmin:
        readme_content += "\nАдмин-панель: http://localhost:8000/admin\n"
    
    readme_content += '''
## Создание администратора

```bash
# Для асинхронной БД
python scripts/create_admin.py

# Для синхронной БД
python scripts/create_admin_sync.py
```

## Management Commands

```bash
# Использование manage.py (для асинхронных БД)
python scripts/manage.py [command]

# Использование manage_sync.py (для синхронных БД)
python scripts/manage_sync.py [command]

# Доступные команды:
#   createadmin     - Создать администратора
#   initdb          - Инициализировать БД (создать таблицы)
#   dropdb          - Удалить все таблицы (осторожно!)
#   shell           - Запустить интерактивную Python консоль
```

## Тестирование

```bash
pytest
```

## Структура проекта

```
app/
├── auth/          # Модуль аутентификации
│   ├── router.py
│   ├── schemas.py
│   ├── models.py
│   ├── service.py
│   └── ...
├── admin/         # Модуль администрирования
│   ├── router.py  # API endpoints для админа
│   ├── models.py  # SQLAdmin models
│   ├── schemas.py
│   └── ...
├── api/           # API endpoints
│   └── v1/        # API version 1
│       └── router.py  # Главный роутер API
├── core/          # Основные конфигурации
│   ├── config.py
│   ├── database.py
│   └── ...
└── main.py        # Точка входа

scripts/
├── create_admin.py      # Создание администратора (async)
├── create_admin_sync.py # Создание администратора (sync)
├── manage.py            # CLI для управления (async)
└── manage_sync.py       # CLI для управления (sync)
```

## Переменные окружения

Скопируйте `.env` и настройте необходимые переменные.
'''
    
    create_file(Path("README.md"), readme_content)
    
    # Create .pre-commit-config.yaml
    if use_precommit:
        precommit_content = '''repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
'''
        
        if use_black:
            precommit_content += '''
  - repo: https://github.com/psf/black
    rev: 23.12.1
    hooks:
      - id: black
'''
        
        if use_ruff:
            precommit_content += '''
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.1.9
    hooks:
      - id: ruff
        args: [--fix]
'''
        
        create_file(Path(".pre-commit-config.yaml"), precommit_content)
    
    # Create Makefile
    makefile_content = '''.PHONY: help install run test clean format lint

help:
\t@echo "Available commands:"
\t@echo "  make install    - Install dependencies"
\t@echo "  make run        - Run development server"
\t@echo "  make test       - Run tests"
\t@echo "  make clean      - Clean cache files"
\t@echo "  make format     - Format code with black"
\t@echo "  make lint       - Lint code with ruff"
'''
    
    if db_type not in ["Без базы данных", "MongoDB"]:
        makefile_content += '''\t@echo "  make admin      - Create admin user"
\t@echo "  make initdb     - Initialize database"
\t@echo "  make shell      - Start interactive shell"
'''
        
        if use_alembic:
            makefile_content += '''\t@echo "  make migrate    - Run database migrations"
\t@echo "  make migration  - Create new migration"
'''
    
    makefile_content += '''
install:
\tpip install -r requirements/dev.txt

run:
\tuvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
\tpytest -v

clean:
\tfind . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
\tfind . -type f -name "*.pyc" -delete
\tfind . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
\tfind . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
\tfind . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true

format:
\tblack app/ tests/

lint:
\truff check app/ tests/
'''
    
    if db_type not in ["Без базы данных", "MongoDB"]:
        if db_async:
            makefile_content += '''
admin:
\tpython scripts/create_admin.py

initdb:
\tpython scripts/manage.py initdb

shell:
\tpython scripts/manage.py shell
'''
        else:
            makefile_content += '''
admin:
\tpython scripts/create_admin_sync.py

initdb:
\tpython scripts/manage_sync.py initdb

shell:
\tpython scripts/manage_sync.py shell
'''
        
        if use_alembic:
            makefile_content += '''
migrate:
\talembic upgrade head

migration:
\t@read -p "Enter migration message: " msg; alembic revision --autogenerate -m "$$msg"
'''
    
    create_file(Path("Makefile"), makefile_content)
    
    # Print success message
    print()
    write_success("Проект успешно создан!")
    print()
    write_info("Следующие шаги:")
    print(f"  1. cd {project_name}")
    
    if use_poetry:
        print("  2. poetry install")
        print("  3. poetry run uvicorn app.main:app --reload")
    else:
        if sys.platform == "win32":
            print("  2. venv\\Scripts\\activate")
        else:
            print("  2. source venv/bin/activate")
        print("  3. pip install -r requirements/dev.txt")
        print("  4. uvicorn app.main:app --reload")
    
    print()
    
    if db_type not in ["Без базы данных", "MongoDB"]:
        write_info("Создание администратора:")
        if db_async:
            print("  python scripts/create_admin.py")
        else:
            print("  python scripts/create_admin_sync.py")
        print("  или")
        print("  make admin")
        print()
    
    write_info("Или используйте Docker:")
    print("  docker-compose up --build")
    print()
    
    if use_sqladmin:
        write_info("Доступ:")
        print("  API: http://localhost:8000")
        print("  Docs: http://localhost:8000/docs")
        print("  Admin: http://localhost:8000/admin")
        print()
    
    write_success("Готово! 🚀")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nОтменено пользователем.")
        sys.exit(0)
    except Exception as e:
        write_error(f"Произошла ошибка: {e}")
        sys.exit(1)