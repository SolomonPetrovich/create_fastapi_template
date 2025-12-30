# FastAPI Project Template Generator

A cross-platform Python script that generates production-ready FastAPI project structures with best practices, database support, authentication, admin panels, and development tools.

## 🌟 Features

- **Cross-platform**: Works on Linux, macOS, and Windows
- **Interactive setup**: Guided prompts for all configuration options
- **Multiple databases**: PostgreSQL, MySQL, SQLite, MongoDB support
- **Async/Sync options**: Choose between asynchronous or synchronous database drivers
- **Admin panel**: Optional SQLAdmin integration for data management
- **Authentication**: JWT authentication with bcrypt password hashing
- **Testing**: pytest configuration with coverage reporting
- **Docker ready**: Dockerfile and docker-compose.yml generation
- **Code quality**: Black formatting, Ruff linting, pre-commit hooks
- **Migrations**: Alembic support for database migrations
- **Management CLI**: Built-in commands for common tasks
- **Poetry support**: Optional Poetry for dependency management

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package installer)

## 🚀 Quick Start

### 1. Download the script

```bash
wget https://your-url/fastapi_generator.py
# or
curl -O https://your-url/fastapi_generator.py
```

### 2. Make it executable (Linux/macOS)

```bash
chmod +x fastapi_generator.py
```

### 3. Run the generator

**Linux/macOS:**
```bash
./fastapi_generator.py
```

**Windows:**
```bash
python fastapi_generator.py
```

**Or use python3 anywhere:**
```bash
python3 fastapi_generator.py
```

### 4. Follow the interactive prompts

The script will ask you questions about:
- Project name and description
- Database type and driver
- Additional components (Redis, Celery, etc.)
- Development tools (Poetry, Docker, testing, linting)

### 5. Navigate to your project and start developing

```bash
cd your-project-name

# With Poetry
poetry install
poetry run uvicorn app.main:app --reload

# With pip
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements/dev.txt
uvicorn app.main:app --reload

# With Docker
docker-compose up --build
```

## 🎯 Configuration Options

### Database Options

| Database | Async Driver | Sync Driver |
|----------|-------------|-------------|
| **PostgreSQL** | asyncpg | psycopg2, psycopg3 |
| **MySQL** | aiomysql | pymysql |
| **SQLite** | aiosqlite | built-in |
| **MongoDB** | motor | - |
| **None** | - | - |

### Additional Components

- ✅ **Alembic** - Database migrations (for SQL databases)
- ✅ **Redis** - Caching and session storage
- ✅ **Celery** - Background task processing
- ✅ **SQLAdmin** - Admin panel for data management
- ✅ **JWT** - JSON Web Token authentication
- ✅ **CORS** - Cross-Origin Resource Sharing

### Development Tools

- ✅ **Poetry** - Modern dependency management
- ✅ **Docker** - Containerization (Dockerfile + docker-compose)
- ✅ **pytest** - Testing framework with coverage
- ✅ **Black** - Code formatting
- ✅ **Ruff** - Fast Python linter
- ✅ **pre-commit** - Git hooks for code quality

## 📁 Generated Project Structure

```
your-project/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── auth/                   # Authentication module
│   │   ├── __init__.py
│   │   ├── router.py          # Auth endpoints
│   │   ├── schemas.py         # Pydantic models
│   │   ├── models.py          # Database models
│   │   ├── service.py         # Business logic
│   │   ├── dependencies.py    # Auth dependencies
│   │   └── utils.py           # Helper functions
│   ├── admin/                  # Admin module
│   │   ├── __init__.py
│   │   ├── router.py          # Admin API endpoints
│   │   ├── schemas.py         # Admin schemas
│   │   ├── models.py          # SQLAdmin models
│   │   ├── service.py         # Admin business logic
│   │   └── utils.py           # Admin utilities
│   ├── api/                    # API routes
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── router.py      # Main API router
│   └── core/                   # Core functionality
│       ├── __init__.py
│       ├── config.py          # Configuration settings
│       ├── database.py        # Database connection
│       ├── models.py          # Base models
│       ├── exceptions.py      # Custom exceptions
│       └── pagination.py      # Pagination utilities
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── conftest.py            # pytest configuration
│   ├── auth/                  # Auth tests
│   ├── api/                   # API tests
│   └── integration/           # Integration tests
├── scripts/                    # Management scripts
│   ├── __init__.py
│   ├── create_admin.py        # Create admin user (async)
│   ├── create_admin_sync.py   # Create admin user (sync)
│   ├── manage.py              # Management CLI (async)
│   ├── manage_sync.py         # Management CLI (sync)
│   └── README.md              # Scripts documentation
├── alembic/                    # Database migrations (optional)
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
├── requirements/               # Requirements files
│   ├── base.txt               # Base dependencies
│   ├── dev.txt                # Development dependencies
│   └── prod.txt               # Production dependencies
├── templates/                  # Template files
├── .env                        # Environment variables
├── .gitignore                 # Git ignore file
├── .pre-commit-config.yaml    # Pre-commit hooks (optional)
├── pyproject.toml             # Poetry config (optional)
├── alembic.ini                # Alembic config (optional)
├── logging.ini                # Logging configuration
├── Dockerfile                 # Docker image (optional)
├── docker-compose.yml         # Docker compose (optional)
├── Makefile                   # Make commands
├── make.bat                   # Make commands (Windows)
└── README.md                  # Project documentation
```

## 🛠️ Management Commands

The generated project includes management scripts for common tasks:

### Create Admin User

```bash
# For async databases
python scripts/create_admin.py

# For sync databases
python scripts/create_admin_sync.py

# Or using make
make admin
```

### Database Management

```bash
# Initialize database (create tables)
python scripts/manage.py initdb

# Drop all tables (careful!)
python scripts/manage.py dropdb

# Interactive Python shell with app context
python scripts/manage.py shell

# Or using make
make initdb
make shell
```

### Alembic Migrations (if enabled)

```bash
# Create a new migration
alembic revision --autogenerate -m "Description"

# Run migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# Or using make
make migration
make migrate
```

### Development Commands

```bash
# Install dependencies
make install

# Run development server
make run

# Run tests
make test

# Format code
make format

# Lint code
make lint

# Clean cache files
make clean
```

## 🔧 Configuration

### Environment Variables

Edit the `.env` file to configure your application:

```env
PROJECT_NAME=your-project-name
DEBUG=True
DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname
SECRET_KEY=your-secret-key-here
REDIS_URL=redis://localhost:6379/0
```

### Database URLs

**PostgreSQL (async):**
```
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
```

**PostgreSQL (sync):**
```
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/dbname
```

**MySQL (async):**
```
DATABASE_URL=mysql+aiomysql://user:password@localhost:3306/dbname
```

**MySQL (sync):**
```
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/dbname
```

**SQLite (async):**
```
DATABASE_URL=sqlite+aiosqlite:///./app.db
```

**SQLite (sync):**
```
DATABASE_URL=sqlite:///./app.db
```

**MongoDB:**
```
DATABASE_URL=mongodb://localhost:27017/dbname
```

## 🐳 Docker Usage

The generated project includes Docker support:

```bash
# Build and run with docker-compose
docker-compose up --build

# Run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

Access the application:
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs
- **Admin Panel**: http://localhost:8000/admin (if SQLAdmin enabled)

## 🧪 Testing

Run tests with pytest:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/auth/test_auth.py

# Run with verbose output
pytest -v

# Or using make
make test
```

## 📚 API Endpoints

The generated project includes these default endpoints:

### Health & Info
- `GET /` - Welcome message
- `GET /health` - Health check

### Authentication (if JWT enabled)
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/auth/me` - Get current user

### Admin (if SQLAdmin enabled)
- `GET /api/v1/admin/stats` - User statistics
- `GET /api/v1/admin/users` - List all users
- `GET /api/v1/admin/users/{user_id}` - Get user by ID
- `PATCH /api/v1/admin/users/{user_id}/toggle-status` - Toggle user status
- `DELETE /api/v1/admin/users/{user_id}` - Delete user

### Interactive Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎨 Code Quality

### Formatting with Black

```bash
# Format all code
black app/ tests/

# Check without modifying
black app/ tests/ --check

# Or using make
make format
```

### Linting with Ruff

```bash
# Lint all code
ruff check app/ tests/

# Auto-fix issues
ruff check app/ tests/ --fix

# Or using make
make lint
```

### Pre-commit Hooks (if enabled)

```bash
# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## 🔐 Security Best Practices

The generated project follows security best practices:

1. **Environment Variables**: Sensitive data in `.env` file (not committed)
2. **Password Hashing**: bcrypt for secure password storage
3. **JWT Tokens**: Secure token-based authentication
4. **CORS**: Configurable Cross-Origin Resource Sharing
5. **SQL Injection Prevention**: SQLAlchemy ORM protects against SQL injection
6. **Input Validation**: Pydantic models validate all inputs

## 📖 Common Issues

### Issue: Virtual environment activation fails on Windows PowerShell

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Or use Command Prompt instead:
```cmd
venv\Scripts\activate.bat
```

### Issue: Colors not showing in Windows terminal

**Solution:** Use Windows Terminal or enable ANSI support in your console.

### Issue: Poetry not found

**Solution:** Install Poetry:
```bash
# Linux/macOS/Windows (WSL)
curl -sSL https://install.python-poetry.org | python3 -

# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

### Issue: Database connection error

**Solution:** Check your `.env` file and ensure:
1. Database is running
2. Credentials are correct
3. Database exists
4. Network/firewall allows connections

## 🤝 Contributing

To contribute to the generator script:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test on Linux, macOS, and Windows
5. Submit a pull request

## 📝 Example Usage

### Minimal Setup (SQLite, no extras)

```bash
$ python3 fastapi_generator.py

==========================================
  FastAPI Project Template Generator
==========================================

Название проекта [fastapi-project]: my-api
Описание проекта [FastAPI application]: My awesome API
Имя автора []: John Doe
Email автора []: john@example.com
Версия Python [3.11]: 3.11

[INFO] Конфигурация базы данных...
Выберите тип базы данных:
  1) PostgreSQL
  2) MySQL
  3) SQLite
  4) MongoDB
  5) Без базы данных
Выберите опцию (1-5): 3
Использовать асинхронный драйвер aiosqlite? [Y/n]: y

[INFO] Дополнительные компоненты...
Использовать Alembic для миграций? [Y/n]: y
Использовать Redis? [y/N]: n
Использовать Celery для фоновых задач? [y/N]: n
Добавить SQLAdmin для админ-панели? [Y/n]: y
Добавить JWT аутентификацию? [Y/n]: y
Включить CORS? [Y/n]: y

[INFO] Инструменты разработки...
Использовать Poetry для управления зависимостями? [Y/n]: n
Создать Dockerfile и docker-compose? [Y/n]: y
Настроить pytest для тестирования? [Y/n]: y
Добавить Black для форматирования кода? [Y/n]: y
Добавить Ruff для линтинга? [Y/n]: y
Настроить pre-commit hooks? [y/N]: n

[INFO] Создание структуры проекта...
[SUCCESS] Виртуальное окружение создано!
[SUCCESS] Проект успешно создан!

[INFO] Следующие шаги:
  1. cd my-api
  2. source venv/bin/activate
  3. pip install -r requirements/dev.txt
  4. uvicorn app.main:app --reload

[INFO] Создание администратора:
  python scripts/create_admin.py
  или
  make admin

[INFO] Или используйте Docker:
  docker-compose up --build

[INFO] Доступ:
  API: http://localhost:8000
  Docs: http://localhost:8000/docs
  Admin: http://localhost:8000/admin

[SUCCESS] Готово! 🚀
```

### Full-Featured Setup (PostgreSQL, all extras)

Choose PostgreSQL with asyncpg, enable Redis, Celery, all dev tools, and Poetry for a complete production-ready setup.

## 📜 License

This script is provided as-is for generating FastAPI projects. Generated projects are yours to license as you see fit.

## 🙏 Acknowledgments

- FastAPI framework by Sebastián Ramírez
- SQLAlchemy ORM
- Pydantic for data validation
- The entire Python community

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the generated project's README.md
- Consult FastAPI documentation: https://fastapi.tiangolo.com

---

**Happy coding!** 🎉