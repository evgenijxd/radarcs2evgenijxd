# ================================================================
# CS2 RADAR – LOCAL SERVER (Python + Flask)
# Serves player data to the web radar.
# Run this on your local machine while playing CS2.
# Requires: pip install flask flask-cors psutil
# ================================================================

from flask import Flask, jsonify
from flask_cors import CORS
import psutil
import time
import random
import json

app = Flask(__name__)
CORS(app)  # Allow requests from the web page

# ================================================================
# 1. CONFIGURATION
# ================================================================
USE_DUMMY_DATA = True  # Set to False when integrating real CS2 memory reading
PLAYER_COUNT = 10      # Number of dummy players to generate
RADAR_SIZE = 2000      # World size in units
# ================================================================

# ================================================================
# 2. DUMMY PLAYER GENERATOR (FOR TESTING)
# ================================================================
def generate_dummy_players(count=PLAYER_COUNT):
    """Generate random player positions for testing."""
    players = []
    names = ['Raze', 'Jett', 'Phoenix', 'Sage', 'Cypher', 'Brimstone', 'Omen', 'Viper', 'Sova', 'Killjoy']
    for i in range(count):
        players.append({
            'id': i,
            'name': names[i % len(names)] + ('' if i < 5 else ''),
            'team': 1 if i < 5 else 2,
            'x': (random.random() - 0.5) * RADAR_SIZE,
            'y': (random.random() - 0.5) * RADAR_SIZE
        })
    return players

# ================================================================
# 3. REAL CS2 MEMORY READING (PLACEHOLDER)
# ================================================================
def get_cs2_players():
    """
    This is where you would read CS2's memory to get player positions.
    For a working cheat, you need to:
    1. Find the game process (cs2.exe)
    2. Read the entity list from memory
    3. Parse each entity's position, team, health, etc.
    4. Return a list of player dicts.

    This requires a memory reader (e.g., using ReadProcessMemory via ctypes or pymem).
    """
    # Placeholder – return dummy data for now
    return generate_dummy_players()

# ================================================================
# 4. FLASK ENDPOINTS
# ================================================================
@app.route('/players', methods=['GET'])
def get_players():
    """Endpoint for the web page to fetch player data."""
    if USE_DUMMY_DATA:
        players = generate_dummy_players()
    else:
        players = get_cs2_players()
    return jsonify({'players': players, 'timestamp': time.time()})

@app.route('/health', methods=['GET'])
def health():
    """Simple health check."""
    return jsonify({'status': 'ok', 'players': PLAYER_COUNT})

if __name__ == '__main__':
    print('[CS2 Radar Server] Starting...')
    print(f'[CS2 Radar Server] Dummy data: {USE_DUMMY_DATA}')
    print('[CS2 Radar Server] Available endpoints:')
    print('  - GET /players  -> returns player data')
    print('  - GET /health   -> health check')
    print('[CS2 Radar Server] Running on http://localhost:8080')
    app.run(host='0.0.0.0', port=8080, debug=False)
