# pages/standings.py
from nicegui import ui
from context.database import get_standings
from pathlib import Path
import asyncio

def standings_page():

    # Dark background
    ui.query('body').style('background-color: #0A0A0F; color: white;')

    # --- CENTERED HEADER ---
    with ui.column().classes('w-full items-center justify-center mt-10 mb-8'):
        if Path('lan_pranty_logo.png').exists():
            ui.image('lan_pranty_logo.png').classes('w-40 h-auto mb-4')

        ui.label('🔥 Aktuální Výsledky 🔥').classes(
            'text-5xl font-extrabold text-[#FF7F11] '
            'drop-shadow-[0_0_15px_#FF7F11] text-center'
        )

    # Main container
    container = ui.column().classes('gap-2 w-full max-w-4xl mx-auto px-6')

    # --- REFRESH FUNCTION ---
    async def refresh_standings():
        with container:
            container.clear()
            rows = get_standings()

            if not rows:
                ui.label('Žádné záznamy.').classes(
                    'text-xl text-white/60 py-4 text-center'
                )
                return

            # TABLE HEADER
            with ui.row().classes(
                'w-full flex-nowrap bg-[#13131A] border border-[#33334D] rounded-lg py-2 px-3'
            ):
                ui.label("Název týmu").classes('w-1/2 text-left text-[#FFA000] font-bold')
                ui.label("Počet bodů").classes('w-1/2 text-right text-[#FFA000] font-bold')

            # TABLE ROWS
            for r in rows:
                team = r["team"]
                points = float(r["total_points"]) if r["total_points"] else 0

                # full-width row
                with ui.row().classes(
                    'w-full flex-nowrap bg-[#1A1A22] border border-[#2A2A3A] '
                    'rounded-lg py-1 px-3 hover:border-[#FF7F11] hover:shadow-[0_0_10px_#FF7F11] '
                    'transition-all duration-200'
                ):
                    ui.label(team).classes('flex-1 text-left text-white text-lg font-semibold')
                    ui.label(str(points)).classes('flex-1 text-right text-[#FFA000] font-bold text-lg')


    # REFRESH BUTTON
    # ui.button('🔄 Obnovit', on_click=lambda: asyncio.create_task(refresh_standings())).classes(
    #     'mt-6 mx-auto block bg-[#FF7F11] hover:bg-[#FF9F31] text-black font-extrabold '
    #     'px-6 py-2 rounded-lg text-lg shadow-[0_0_12px_#FF7F11] '
    #     'hover:shadow-[0_0_20px_#FF7F11] transition-all duration-200'
    # )

    # Initial load
    asyncio.create_task(refresh_standings())
