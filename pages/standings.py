# pages/standings.py
from nicegui import ui
from context.database import get_standings
from pathlib import Path
import asyncio

def standings_page():
    # Header
    with ui.row().classes('items-center gap-6'):
        if Path('lan_pranty_logo.png').exists():
            ui.image('lan_pranty_logo.png').classes('w-48 h-auto')
        ui.label('Aktuální výsledky').classes('text-4xl font-extrabold')

    container = ui.column().classes('gap-2 w-full max-w-5xl')

    async def refresh_standings():
        # tell NiceGUI where the elements go
        with container:
            container.clear()
            rows = get_standings()
            if not rows:
                ui.label('Žádné záznamy.').classes('text-lg text-white/70').style('padding: 8px')
                return
            for r in rows:
                team = r['team']
                points = float(r['total_points']) if r['total_points'] else 0
                with ui.row().classes('items-center justify-between bg-white/5 p-3 rounded'):
                    ui.markdown(f"**{team}** - {points} bodů")

    ui.button('Obnovit', on_click=lambda: asyncio.create_task(refresh_standings())).classes('bg-blue-500 mt-2')
    asyncio.create_task(refresh_standings())
