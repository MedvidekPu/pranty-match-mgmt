from nicegui import ui

def notify_success(message: str):
    ui.notify(message, color='positive')

def notify_error(message: str):
    ui.notify(message, color='negative')

def format_match_row(row):
    """Return formatted text for history"""
    return f"#{row['rowid']} · {row['team']} · {row['game']} · {row['ip']} · {row['points_team1']} / {row['points_team2']}"
