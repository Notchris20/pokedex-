# Pokedex Flask Application

A simple, elegant Pokedex web application built with Flask and the PokéAPI. Browse through the first 150 Pokémon, view detailed information, and search by name.

## Features

- **Browse Pokémon**: View all 150 Pokémon in a beautiful grid layout
- **Detailed Views**: Click on any Pokémon to see detailed information including:
  - Height and weight
  - Type(s)
  - Abilities
  - Base stats with visual bars
  - Official artwork
- **Search Functionality**: Search Pokémon by name
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Color-coded Types**: Each Pokémon type has its own distinct color

## Requirements

- Python 3.7+
- Flask 3.0+
- Requests library

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd pokedex
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Explore the Pokedex:
   - **Home Page**: Browse all 150 Pokémon
   - **Pokémon Details**: Click on any card to see detailed information
   - **Search**: Use the search bar to find Pokémon by name

## Project Structure

```
pokedex/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page with Pokémon grid
│   ├── detail.html       # Detailed Pokémon view
│   ├── search.html       # Search results page
│   └── error.html        # Error page
└── static/
    └── css/
        └── style.css     # CSS styling
```

## API

This application uses the free [PokéAPI](https://pokeapi.co/):
- No authentication required
- Public API endpoints for Pokémon data
- Rate limited for public use

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Display all Pokémon |
| `/pokemon/<id>` | GET | Show detailed view of a specific Pokémon |
| `/search` | GET | Search Pokémon by name |

## Deployment

This application is ready for deployment to various platforms:

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser to `http://localhost:5000`

### Production Deployment

#### Heroku

1. Create a Heroku app:
```bash
heroku create your-pokedex-app
```

2. Set environment variables:
```bash
heroku config:set FLASK_DEBUG=False
heroku config:set SECRET_KEY=your-secret-key-here
```

3. Deploy:
```bash
git push heroku main
```

#### Docker

1. Build the Docker image:
```bash
docker build -t pokedex .
```

2. Run the container:
```bash
docker run -p 5000:5000 pokedex
```

#### Railway, Render, or Vercel

1. Connect your GitHub repository
2. Set environment variables:
   - `FLASK_DEBUG=False`
   - `SECRET_KEY=your-secret-key-here`
3. Deploy automatically

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_DEBUG` | `False` | Enable/disable debug mode |
| `SECRET_KEY` | `dev-secret-key` | Flask secret key for sessions |
| `HOST` | `0.0.0.0` | Server host |
| `PORT` | `5000` | Server port |

## Customization

You can customize the following:

- **Pokémon Limit**: Modify the `limit` parameter in `get_pokemon_list()` to display more/fewer Pokémon
- **Styling**: Edit `static/css/style.css` to change colors and layout
- **Additional Features**: Add more routes and templates as needed

## Colors & Design

- **Primary Color**: Red (#ff0000) - Pokéball inspired
- **Secondary Color**: Yellow (#ffcc00) - Pokéball accent
- **Type Colors**: Each Pokémon type has its own unique badge color

## Future Enhancements

- Filter by type
- Sort Pokémon (by ID, name, stats, etc.)
- Favorite Pokémon list
- Evolution chains
- Compare multiple Pokémon
- Dark mode toggle

## License

This project is open source. See LICENSE file for details.

## Credits

- Data source: [PokéAPI](https://pokeapi.co/)
- Built with [Flask](https://flask.palletsprojects.com/)
- Pokemon is a trademark of Nintendo/Game Freak

---

Enjoy exploring the Pokedex! 🔴