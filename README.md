LAN Party Tournament Manager
===========================

A web-based LAN party tournament manager built with Python and NiceGUI. Track ongoing matches, submit results, view standings, and maintain a match history in a stylish, LAN-party-themed interface.

Features
--------

- 🎮 New Match Registration: Add matches with teams, game, and server IP.
- ⚔️ Ongoing Matches: Track live matches and submit results.
- 🏆 Standings: View current points for all teams in a stylized table.
- 📜 History: Browse past matches and delete entries if needed.
- 🔄 Dynamic Refresh: Refresh standings, history, and ongoing matches.
- 🌌 LAN Party Theme: Dark nerdy design with orange highlights and glowing effects.

Screenshots
-----------

| New Match Page | Standings | History | Ongoing Matches |
|----------------|-----------|--------|----------------|
| ![New Match](screenshots/new_match.png) | ![Standings](screenshots/standings.png) | ![History](screenshots/history.png) | ![Ongoing](screenshots/ongoing.png) |

Installation
------------

1. Clone the repository:

   git clone https://github.com/yourusername/lan-party-manager.git
   cd lan-party-manager

2. Create a virtual environment (recommended):

   python -m venv venv

3. Activate the virtual environment:

   - Windows: venv\Scripts\activate
   - Linux / Mac: source venv/bin/activate

4. Install dependencies:

   pip install -r requirements.txt

5. Run the application:

   python main.py

6. Open your browser and go to:

   http://localhost:8080

Usage
-----

- Navigate using the top menu to access Standings, New Match, History, Ongoing Matches, and Countdown.
- Add a new match under New Match, then manage results in Ongoing Matches.
- Standings and history automatically update when results are submitted.

Project Structure
-----------------

lan-party-manager/
│
├─ main.py                 # Main entry point
├─ requirements.txt        # Project dependencies
├─ context/
│   └─ database.py         # Database helpers (SQLite)
├─ pages/
│   ├─ standings.py        # Standings page
│   ├─ new_match.py        # New match page
│   ├─ history.py          # Match history page
│   ├─ ongoing.py          # Ongoing matches page
│   └─ countdown.py        # Countdown page
├─ helpers.py              # Notification helpers
├─ styles.py               # CSS / styling helpers
└─ lan_pranty_logo.png     # Logo image

Dependencies
------------

- Python 3.11+
- NiceGUI
- SQLite (built-in with Python)

Customization
-------------

- Add or remove games in new_match.py under the `games` list.
- Add or remove teams in new_match.py under the `current_teams` list.
- Update CSS in styles.py or directly in pages to customize colors, fonts, and glow effects.

License
-------

MIT License © 2025 Your Name

Acknowledgements
----------------

- Built with NiceGUI for fast, reactive Python web UIs.
- Inspired by LAN parties and competitive gaming events.
