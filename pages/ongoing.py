from nicegui import ui
from context.database import get_standings, get_history, submit_match_result, get_ongoing_matches
import asyncio

def ongoing_page():
    ui.label('Probíhající zápasy').classes('text-4xl font-bold mb-4')
    container = ui.column().classes('gap-4 w-full max-w-5xl')

    def refresh():
        container.clear()
        matches = get_ongoing_matches()  # matches where completed = 0
        if not matches:
            ui.label('Žádné probíhající zápasy.').classes('text-lg text-white/70')
            return

        for m in matches:
            match_id = m['id']
            t1, t2 = m['team1'], m['team2']
            ip = m['ip']
            g = m['game']

            with container:
                with ui.row().classes('items-center gap-4 bg-white/5 p-3 rounded'):
                    ui.markdown(f"**{t1} × {t2}** – {g} – IP: {ip}").classes('grow')

                    p1_input = ui.select([0, 0.5, 1, 2], label='Body Tým 1', value=0).props('outlined').classes('w-24')
                    p2_input = ui.select([0, 0.5, 1, 2], label='Body Tým 2', value=0).props('outlined').classes('w-24')

                    def submit_result(mid=match_id, inp1=p1_input, inp2=p2_input):
                        try:
                            submit_match_result(mid, float(inp1.value), float(inp2.value))
                            ui.notify('Výsledek uložen.', color='green')
                            refresh()  # refresh ongoing matches
                        except Exception as e:
                            ui.notify(f'Chyba: {e}', color='red')

                    ui.button('Odeslat', on_click=submit_result).classes('bg-blue-500 text-white')
    ui.button('Obnovit', on_click=refresh).classes('bg-blue-500 mt-2')
    refresh()
