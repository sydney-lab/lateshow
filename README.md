# Late Show API

A Flask REST API for managing episodes, guests, and their appearances on a late-night talk show.

## Features

- Manage episodes with dates and numbers
- Track guests with names and occupations
- Record guest appearances on episodes with ratings
- Full CRUD operations with proper validations
- RESTful API endpoints

## Data Model

The application uses three main models:

- **Episode**: Represents a show episode with date and number
- **Guest**: Represents a guest with name and occupation
- **Appearance**: Junction table linking episodes and guests with ratings (1-5)

### Relationships

- An Episode has many Guests through Appearances
- A Guest has many Episodes through Appearances
- An Appearance belongs to both an Episode and a Guest

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd lateshow
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
python seed.py
```

5. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Episodes

#### GET /episodes
Returns all episodes.

**Response:**
```json
[
  {
    "id": 1,
    "date": "1/11/99",
    "number": 1
  },
  {
    "id": 2,
    "date": "1/12/99",
    "number": 2
  }
]
```

#### GET /episodes/:id
Returns a specific episode with its appearances.

**Response (Success):**
```json
{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "episode_id": 1,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      },
      "guest_id": 1,
      "id": 1,
      "rating": 4
    }
  ]
}
```

**Response (Not Found):**
```json
{
  "error": "Episode not found"
}
```

### Guests

#### GET /guests
Returns all guests.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Michael J. Fox",
    "occupation": "actor"
  },
  {
    "id": 2,
    "name": "Sandra Bernhard",
    "occupation": "Comedian"
  }
]
```

### Appearances

#### POST /appearances
Creates a new appearance linking a guest to an episode.

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 100,
  "guest_id": 123
}
```

**Response (Success):**
```json
{
  "id": 162,
  "rating": 5,
  "guest_id": 3,
  "episode_id": 2,
  "episode": {
    "date": "1/12/99",
    "id": 2,
    "number": 2
  },
  "guest": {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
}
```

**Response (Validation Error):**
```json
{
  "errors": ["Rating must be between 1 and 5"]
}
```

## Validations

- **Appearance rating**: Must be between 1 and 5 (inclusive)
- **Foreign keys**: Episode and Guest must exist when creating an Appearance

## Database

The application uses SQLite by default. The database file (`lateshow.db`) will be created automatically when you run the seed script.

## Testing

You can test the API using the provided Postman collection or any HTTP client like curl:

```bash
# Get all episodes
curl http://localhost:5000/episodes

# Get specific episode
curl http://localhost:5000/episodes/1

# Get all guests
curl http://localhost:5000/guests

# Create new appearance
curl -X POST http://localhost:5000/appearances \
  -H "Content-Type: application/json" \
  -d '{"rating": 4, "episode_id": 1, "guest_id": 2}'
```

## Project Structure

```
lateshow/
├── app.py              # Main Flask application
├── seed.py             # Database seeding script
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── lateshow.db        # SQLite database (created after seeding)
```

## Technologies Used

- **Flask**: Web framework
- **SQLAlchemy**: ORM for database operations
- **Flask-Migrate**: Database migrations
- **SQLAlchemy-serializer**: JSON serialization for models
- **SQLite**: Database (default)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is for educational purposes.