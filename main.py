from nicegui import ui
from context.database import init_db
from pages import standings, new_match, history, countdown, ongoing

init_db()

# use a single "root page" function
def main_page():
    # top navigation
    with ui.row().classes('items-center justify-between px-6 py-4'):
        ui.label('LAN Turnaj – Ruční zadávání výsledků').classes('text-2xl font-bold')
        with ui.row().classes('gap-2'):
            ui.link('Odpočet', '/countdown').classes('bg-orange-500 text-black px-4 py-2 rounded')
            ui.link('Standings', '/').classes('px-4 py-2')
            ui.link('Nový zápas', '/new').classes('px-4 py-2')
            ui.link('Historie', '/history').classes('px-4 py-2')
            ui.link('Probíhající zápasy', '/ongoing').classes('px-4 py-2')

# now register pages using decorators inside functions
@ui.page('/')
def home():
    main_page()
    standings.standings_page()

@ui.page('/new')
def new_page():
    main_page()
    new_match.new_match_page()

@ui.page('/history')
def history_page():
    main_page()
    history.history_page()

@ui.page('/ongoing')
def ongoing_page():
    main_page()
    ongoing.ongoing_page()

@ui.page('/countdown')
def countdown_page():
    countdown.create_countdown(seconds=10)

if __name__ == '__main__':
    ui.run(title='LAN Turnaj', port=8080, reload=False)
