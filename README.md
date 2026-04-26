# G3 Group 3 MVC API

FastAPI backend for managing agricultural surfaces, cultures, and trees using MVC Architecture.

## Architecture

```
G3_Group3_MVC/
│
├── models/                    # Models (Data Layer)
│   ├── cultures.py            # Culture models
│   ├── arbres.py              # Tree models
│   ├── superficies.py         # Surface models
│   ├── recensement.py         # Survey models
│   └── __init__.py
│
├── controllers/               # Controllers (Business Logic Layer)
│   ├── cultures_controller.py
│   ├── arbres_controller.py
│   ├── superficies_controller.py
│   └── __init__.py
│
├── routes/                    # Routes (Presentation Layer)
│   ├── cultures_routes.py
│   ├── arbres_routes.py
│   ├── superficies_routes.py
│   └── __init__.py
│
├── config/                    # Configuration
│   └── database.py            # Database configuration
│
├── utils/                     # Utilities
│   └── __init__.py
│
├── .vscode/                   # VS Code settings
│   └── settings.json
│
├── main.py                    # FastAPI application entry point
├── requirements.txt           # Dependencies
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## MVC Architecture Explained

### Models (models/)
- **Purpose**: Define database structure and data models
- **Technology**: SQLAlchemy ORM
- **Files**:
  - `cultures.py` - Culture, TypeCulture, CategorieCulture models
  - `arbres.py` - Arbre, TypeArbre models
  - `superficies.py` - Superficie, TypeSuperficie models
  - `recensement.py` - Recensement model

### Controllers (controllers/)
- **Purpose**: Business logic and data manipulation
- **Technology**: Python classes with static methods
- **Files**:
  - `cultures_controller.py` - Culture business logic
  - `arbres_controller.py` - Tree business logic
  - `superficies_controller.py` - Surface business logic

### Routes (routes/)
- **Purpose**: API endpoints and HTTP request handling
- **Technology**: FastAPI routers
- **Files**:
  - `cultures_routes.py` - Culture API endpoints
  - `arbres_routes.py` - Tree API endpoints
  - `superficies_routes.py` - Surface API endpoints

## Installation

1. **Clone and setup:**
```bash
cd G3_Group3_MVC
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Database setup:**
```bash
# PostgreSQL
CREATE DATABASE agriculture_db;
psql -d agriculture_db -f create_g3_tables.sql

# Set environment variable
export DATABASE_URL="postgresql://username:password@localhost:5432/agriculture_db"
```

## Running the Application

Start the development server:
```bash
python main.py
```

The API will be available at:
- API: `http://localhost:8000`
- Interactive Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Cultures (`/cultures`)

#### Categories
- `GET /cultures/categories` - Get all culture categories
- `GET /cultures/categories/{id}` - Get category by ID
- `POST /cultures/categories` - Create new category

#### Type Cultures
- `GET /cultures/types` - Get all type cultures
- `GET /cultures/types/{id}` - Get type culture by ID
- `GET /cultures/categories/{category_id}/types` - Get types by category
- `POST /cultures/types` - Create new type culture

#### Cultures
- `GET /cultures/` - Get all cultures
- `GET /cultures/recensement/{recensement_id}` - Get cultures by survey
- `POST /cultures/` - Create new culture
- `PUT /cultures/recensement/{recensement_id}/type/{type_culture_id}` - Update culture
- `DELETE /cultures/recensement/{recensement_id}/type/{type_culture_id}` - Delete culture

### Arbres (`/arbres`)

#### Type Arbres
- `GET /arbres/types` - Get all type arbres
- `GET /arbres/types/{id}` - Get type arbre by ID
- `POST /arbres/types` - Create new type arbre

#### Arbres
- `GET /arbres/` - Get all arbres
- `GET /arbres/recensement/{recensement_id}` - Get arbres by survey
- `POST /arbres/` - Create new arbre
- `PUT /arbres/recensement/{recensement_id}/type/{type_arbre_id}` - Update arbre
- `DELETE /arbres/recensement/{recensement_id}/type/{type_arbre_id}` - Delete arbre

### Superficies (`/superficies`)

#### Type Superficies
- `GET /superficies/types` - Get all type superficies
- `GET /superficies/types/{id}` - Get type superficie by ID
- `GET /superficies/types/categorie/{categorie}` - Get types by category
- `POST /superficies/types` - Create new type superficie

#### Superficies
- `GET /superficies/` - Get all superficies
- `GET /superficies/recensement/{recensement_id}` - Get superficies by survey
- `POST /superficies/` - Create new superficie
- `PUT /superficies/recensement/{recensement_id}/type/{type_superficie_id}` - Update superficie
- `DELETE /superficies/recensement/{recensement_id}/type/{type_superficie_id}` - Delete superficie
- `GET /superficies/recensement/{recensement_id}/statistics` - Get statistics

## Development with VS Code

The project includes VS Code configuration:

1. **Python Environment**: Configured to use `./venv/bin/python`
2. **Linting**: Pylint enabled
3. **Formatting**: Black formatter with 88 character line length
4. **Testing**: Pytest configured
5. **Auto-format**: Format on save enabled
6. **Import Organization**: Auto-organize imports on save

## Database Schema

The API uses the following tables from the provided SQL schema:

- `categorie_culture` - Culture categories
- `type_culture` - Types of cultures
- `cultures` - Culture records linked to surveys
- `type_arbre` - Types of trees
- `arbres` - Tree records linked to surveys
- `type_superficie` - Types of surfaces
- `superficies` - Surface records linked to surveys

## Technology Stack

- **Backend**: FastAPI
- **Architecture**: MVC (Model-View-Controller)
- **ORM**: SQLAlchemy
- **Database**: PostgreSQL
- **Validation**: Pydantic
- **API Documentation**: OpenAPI/Swagger
- **Development**: VS Code with Python extensions

## MVC Flow Example

1. **Request**: `GET /cultures/categories`
2. **Route**: `cultures_routes.py` handles the HTTP request
3. **Controller**: `cultures_controller.py` processes business logic
4. **Model**: `cultures.py` interacts with database
5. **Response**: Data flows back through Controller → Route → Client

## Features

- ✅ **MVC Architecture** - Clean separation of concerns
- ✅ **RESTful API** - Standard HTTP methods and status codes
- ✅ **Database Integration** - SQLAlchemy ORM with PostgreSQL
- ✅ **Data Validation** - Pydantic schemas
- ✅ **Auto Documentation** - Interactive API docs
- ✅ **Error Handling** - Proper HTTP error responses
- ✅ **CORS Support** - Cross-origin resource sharing
- ✅ **VS Code Integration** - Development environment setup

## Next Steps

1. **Database Setup**: Install PostgreSQL and run the schema
2. **Testing**: Create unit tests for controllers and routes
3. **Authentication**: Add JWT authentication
4. **Frontend**: Connect with React/Vue.js frontend
5. **Deployment**: Docker containerization and production setup

## Contributing

1. Follow MVC architecture principles
2. Add tests for new features
3. Update documentation
4. Use proper error handling
5. Follow Python coding standards

## License

This project is part of the G3 Agricultural Management System.
