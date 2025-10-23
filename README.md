# Personal Website

A professional personal website built with Flask, featuring a portfolio, resume, and contact form.

## Features

- **Home Page**: Professional introduction and overview
- **About**: Personal background and interests
- **Resume**: Professional experience and skills
- **Projects**: Portfolio with database-driven project management
- **Contact**: Contact form for professional inquiries

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Deployment**: Docker & Docker Compose
- **CI/CD**: GitHub Actions
- **Testing**: pytest

## Local Development

### Prerequisites
- Python 3.11+
- Docker and Docker Compose

### Running Locally

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Docker_assignment
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```
   
   The website will be available at `http://localhost:5002`

### Running with Docker

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

2. **Access the website**
   Open `http://localhost:5002` in your browser

3. **Stop the container**
   ```bash
   docker-compose down
   ```

## Testing

Run the automated test suite:

```bash
pytest -v
```

Tests include:
- Flask route testing
- Database functionality testing
- File upload validation testing

## GitHub Codespaces

This project is configured to run in GitHub Codespaces:

1. Click the "Code" button on GitHub
2. Select "Create codespace on main"
3. Wait for the environment to build
4. Run `python app.py` in the terminal
5. Open the application when prompted

## CI/CD Pipeline

The project includes GitHub Actions for:
- Automated testing with pytest
- Code linting with flake8
- Docker build and run testing
- Continuous integration on every push

## Project Structure

```
├── app.py                 # Main Flask application
├── DAL.py                 # Database access layer
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── .github/
│   └── workflows/
│       └── python-app.yml # GitHub Actions CI/CD
├── templates/            # HTML templates
├── static/               # CSS, images, and static files
├── test_app.py          # Flask application tests
└── test_database.py     # Database functionality tests
```

## Database Schema

The application uses SQLite with the following schema:

```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    image_filename TEXT,
    tech_stack TEXT,
    github_link TEXT,
    created_date DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `pytest -v`
5. Submit a pull request

## License

This project is open source and available under the MIT License.
