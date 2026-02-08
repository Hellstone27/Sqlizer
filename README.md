# SQLizer

SQLizer is an intelligent property search and chat application powered by AI agents, built with FastAPI and LangChain. The application enables natural language queries for property searches and provides an interactive chat interface for property-related questions.

## Features

- **Natural Language Property Search**: Search for properties using conversational queries powered by AI agents
- **Intelligent Chat Interface**: WebSocket-based real-time chat for property inquiries
- **AI-Powered SQL Generation**: Automatically generates SQL queries from natural language using LangChain and Azure OpenAI
- **Property Management**: Comprehensive property database with detailed information including features, locations, and dealers
- **Database Migrations**: Alembic integration for seamless database schema management

## Tech Stack

- **Framework**: FastAPI
- **Database**: SQL Server (via SQLAlchemy + pyodbc)
- **AI/ML**: 
  - LangChain & LangGraph for agent orchestration
  - Azure OpenAI for LLM and embeddings
  - Vector store for semantic search
- **Migration**: Alembic
- **Server**: Uvicorn

## Project Structure

```
SQLizer/
├── alembic/                      # Database migration scripts
│   ├── versions/                 # Migration version files
│   └── env.py                    # Alembic environment configuration
├── Business/                     # Business logic layer
│   ├── Dependencies/             # Dependency injection
│   │   ├── chatServiceDep.py
│   │   ├── propertyServiceDep.py
│   │   └── searchServiceDep.py
│   ├── Mappers/                  # DTO mapping logic
│   │   └── schemaToDtoMapper.py
│   ├── Models/                   # DTOs and request/response models
│   │   ├── chatRequestDto.py
│   │   ├── dealerResponseDto.py
│   │   ├── propertyResponseDto.py
│   │   ├── searchRequestDto.py
│   │   └── searchResponseDto.py
│   └── Services/                 # Business services
│       ├── chatService.py        # AI chat workflow service
│       ├── propertyService.py    # Property business logic
│       └── searchService.py      # AI-powered search service
├── Controllers/                  # API endpoints
│   ├── chatController.py         # WebSocket chat endpoint
│   ├── propertyController.py     # Property REST endpoints
│   └── searchController.py       # Search REST endpoints
├── Core/                         # Core configurations
│   ├── constants.py              # Application constants
│   ├── prompts.py                # AI prompt templates
│   └── setup.py                  # Application initialization
├── Repo/                         # Data access layer
│   ├── Core/
│   │   ├── dbSetup.py            # Database configuration
│   │   └── seed.py               # Database seeding scripts
│   ├── Schemas/                  # SQLAlchemy models
│   │   ├── City.py
│   │   ├── Country.py
│   │   ├── Currency.py
│   │   ├── Dealer.py
│   │   ├── DealType.py
│   │   ├── Feature.py
│   │   ├── FeatureMapping.py
│   │   ├── Orientation.py
│   │   ├── Property.py
│   │   ├── PropertyPic.py
│   │   ├── PropertyType.py
│   │   ├── State.py
│   │   └── Town.py
│   ├── Scripts/                  # SQL scripts
│   │   ├── cleanup.sql
│   │   ├── seed.sql
│   │   └── Views/
│   │       └── propertyDetailsView.sql
│   └── propertyRepository.py     # Data access methods
├── main.py                       # Application entry point
├── requirements.txt              # Python dependencies
├── alembic.ini                   # Alembic configuration
└── envTemplate.txt               # Environment variables template

```

## Prerequisites

- Python 3.9+
- SQL Server database
- Azure OpenAI account with:
  - LLM model deployment (e.g., GPT-4)
  - Embedding model deployment (e.g., text-embedding-ada-002)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd SQLizer
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   
   Create a `.env` file in the root directory based on `envTemplate.txt`:
   ```env
   # Database Configuration
   DATABASE_CONNECTION_STRING=mssql+pyodbc://username:password@server/database?driver=ODBC+Driver+17+for+SQL+Server
   AGENT_DATABASE_CONNECTION_STRING=mssql+pyodbc://username:password@server/agent_db?driver=ODBC+Driver+17+for+SQL+Server
   
   # Azure OpenAI Configuration
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_LLM_MODEL_KEY=your-api-key
   AZURE_LLM_MODEL_VERSION=2024-02-15-preview
   AZURE_LLM_MODEL_DEPLOYMENT_NAME=gpt-4
   AZURE_EMBEDDING_MODEL_KEY=your-api-key
   AZURE_EMBEDDING_MODEL_VERSION=2
   AZURE_EMBEDDING_MODEL_DEPLOYMENT_NAME=text-embedding-ada-002
   ```

5. **Set up the database**
   
   Run Alembic migrations:
   ```bash
   # Generate migration (if needed)
   alembic revision --autogenerate -m "Initial migration"
   
   # Apply migrations
   alembic upgrade head
   
   # Run post-migration scripts (if configured)
   alembic -x postMigration=True upgrade head
   ```

6. **Seed the database** (optional)
   
   Execute the seed scripts in `Repo/Scripts/seed.sql` to populate initial data.

## Running the Application

### Development Mode

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once the application is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Chat
- `WebSocket /chat/chat/user` - Real-time chat interface for property inquiries

### Property
- `GET /property/*` - Property-related endpoints (check propertyController.py for details)

### Search
- `POST /search/*` - AI-powered property search endpoints (check searchController.py for details)

## How It Works

### 1. Natural Language Search
The search service uses LangChain agents to:
1. Understand natural language queries
2. Generate appropriate SQL queries
3. Execute queries against the property database
4. Format and return results as structured DTOs

### 2. AI Chat
The chat service implements a LangGraph workflow:
1. Accepts user messages via WebSocket
2. Maintains conversation context per thread
3. Retrieves relevant property information
4. Generates contextual responses using Azure OpenAI
5. Streams responses back to the client in real-time

### 3. Vector Store Integration
- Embeddings are generated using Azure OpenAI
- Vector store enables semantic search capabilities
- Agent uses RAG (Retrieval Augmented Generation) for accurate responses

## Database Schema

The application manages the following entities:
- **Property**: Main property information
- **Dealer**: Property dealers/agents
- **Location**: Country, State, City, Town hierarchy
- **Features**: Property features with many-to-many mapping
- **PropertyType**: Types of properties (apartment, house, etc.)
- **DealType**: Sale, rent, lease options
- **Currency**: Multi-currency support
- **Orientation**: Property orientation/direction

## Development

### Adding New Migrations

```bash
# Auto-generate migration from model changes
alembic revision --autogenerate -m "Description of changes"

# Review the generated migration in alembic/versions/

# Apply migration
alembic upgrade head
```

### Project Patterns

- **Dependency Injection**: Services are injected via FastAPI's dependency system
- **DTO Pattern**: Request/Response models separate from database schemas
- **Repository Pattern**: Data access abstracted in repository layer
- **Service Layer**: Business logic encapsulated in service classes

## Contributing

1. Create a feature branch
2. Make your changes
3. Generate and test migrations if database changes are involved
4. Submit a pull request

---

**Note**: This application requires valid Azure OpenAI credentials and a properly configured SQL Server database to function.
