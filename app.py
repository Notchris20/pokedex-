from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# Configuration
app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Pokemon API endpoint
POKEMON_API = "https://pokeapi.co/api/v2"

# Cache for pokemon list
pokemon_cache = {}

def get_pokemon_list():
    """Fetch list of first 150 Pokemon"""
    try:
        response = requests.get(f"{POKEMON_API}/pokemon?limit=150")
        return response.json()['results']
    except:
        return []

def get_pokemon_details(pokemon_id):
    """Fetch detailed information about a specific Pokemon"""
    try:
        response = requests.get(f"{POKEMON_API}/pokemon/{pokemon_id}")
        data = response.json()
        return {
            'id': data['id'],
            'name': data['name'].capitalize(),
            'image': data['sprites']['other']['official-artwork']['front_default'],
            'height': data['height'] / 10,  # Convert to meters
            'weight': data['weight'] / 10,  # Convert to kg
            'types': [t['type']['name'].capitalize() for t in data['types']],
            'abilities': [a['ability']['name'].capitalize() for a in data['abilities']],
            'stats': {s['stat']['name']: s['base_stat'] for s in data['stats']}
        }
    except:
        return None

@app.route('/')
def index():
    """Display list of Pokemon"""
    pokemon_list = get_pokemon_list()
    pokemon_data = []
    
    for i, poke in enumerate(pokemon_list, 1):
        pokemon_data.append({
            'id': i,
            'name': poke['name'].capitalize(),
            'url': poke['url']
        })
    
    return render_template('index.html', pokemon=pokemon_data)

@app.route('/pokemon/<int:pokemon_id>')
def pokemon_detail(pokemon_id):
    """Display detailed view of a specific Pokemon"""
    details = get_pokemon_details(pokemon_id)
    
    if not details:
        return render_template('error.html', message=f"Pokemon {pokemon_id} not found")
    
    return render_template('detail.html', pokemon=details)

@app.route('/search')
def search():
    """Search for Pokemon by name or ID"""
    query = request.args.get('q', '').lower()
    
    if not query:
        return render_template('search.html', results=[], query='')
    
    pokemon_list = get_pokemon_list()
    results = [
        {'id': i, 'name': poke['name'].capitalize()}
        for i, poke in enumerate(pokemon_list, 1)
        if query in poke['name'].lower()
    ]
    
    return render_template('search.html', results=results, query=query)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    app.run(debug=app.config['DEBUG'], host=host, port=port)
