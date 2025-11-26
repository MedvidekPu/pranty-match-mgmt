# pages/ongoing.py
from nicegui import ui
from context.database import get_ongoing_matches, submit_match_result
import asyncio

def ongoing_page():
    ui.add_head_html("""
<style>
/* Already existing styles... */

/* Make selected value in the dark field white */
.custom-select .q-field__native {
    color: white !important;
}

/* Dropdown menu background */
.q-menu {
    background-color: white !important;
}

/* Items inside dropdown */
.q-menu .q-item__label {
    color: black !important;
}

/* Highlighted item in dropdown */
.q-item.q-item--active,
.q-item:hover {
    background-color: #FF7F11 !important;
    color: black !important;
}

/* This forces the selected value text to stay white in dark input after selection */
.custom-select .q-field__native.q-field__native--filled {
    color: white !important;
}
</style>
    """)
    # Dark background
    ui.query('body').style('background-color: #0A0A0F; color: white;')

    # --- Centered header ---
    with ui.column().classes('w-full items-center justify-center mt-10 mb-8'):
        ui.label('⚔️ Probíhající zápasy ⚔️').classes(
            'text-5xl font-extrabold text-[#FF7F11] drop-shadow-[0_0_15px_#FF7F11] text-center'
        )

    # Main container
    container = ui.column().classes('gap-4 w-full max-w-5xl mx-auto px-6')

    # --- Refresh function ---
    def refresh():
        container.clear()
        matches = get_ongoing_matches()  # matches where completed = 0

        if not matches:
            ui.label('Žádné probíhající zápasy.').classes(
                'text-xl text-white/60 text-center py-4'
            )
            return

        for m in matches:
            match_id = m['id']
            t1, t2 = m['team1'], m['team2']
            ip = m['ip']
            g = m['game']

            with container:
                with ui.row().classes(
                    'items-center justify-between bg-[#13131A] border border-[#2A2A33] rounded-lg p-4 '
                    'hover:shadow-[0_0_15px_#FF7F11] transition-all duration-200'
                ):
                    # Left team block
                    with ui.row().classes('w-1/3 justify-end'):
                        ui.markdown(f"**{t1}**").style('color: white; font-size: 1.25rem; font-weight: 600;')

                    # VS sword & middle info
                    ui.label("⚔️").classes(
                        "text-3xl mx-4 drop-shadow-[0_0_5px_#FF7F11]"
                    )

                                        # Right team block
                    with ui.row().classes('w-1/3 justify-start'):
                        ui.markdown(f"**{t2}**").style('color: white; font-size: 1.25rem; font-weight: 600;')
                    ui.markdown(f"**{g} – IP: {ip}**").classes(
                        'text-[#FFA000] font-semibold text-lg text-center grow'
                    )

                    # Points input
                    with ui.row().classes('gap-2 ml-4'):
                        p1_input = ui.select([0, 0.5, 1, 2], label='Body Tým 1', value=0).props('outlined').classes(
                            'w-40 bg-white text-white border border-[#33334D] focus:border-[#FF7F11] text-center'
                        )
                        p2_input = ui.select([0, 0.5, 1, 2], label='Body Tým 2', value=0).props('outlined').classes(
                            'w-40 bg-white text-white border border-[#33334D] focus:border-[#FF7F11] text-center'
                        )

                        # Submit button
                        def submit_result(mid=match_id, inp1=p1_input, inp2=p2_input):
                            try:
                                submit_match_result(mid, float(inp1.value), float(inp2.value))
                                ui.notify('Výsledek uložen.', color='green')
                                refresh()
                            except Exception as e:
                                ui.notify(f'Chyba: {e}', color='red')

                        ui.button('Odeslat', on_click=submit_result).classes(
                            'bg-[#FF7F11] hover:bg-[#FF9F31] text-black font-bold px-4 py-2 rounded-lg '
                            'shadow-[0_0_12px_#FF7F11] hover:shadow-[0_0_20px_#FF7F11] transition-all duration-200'
                        )

    # Refresh button
        # ui.button('🔄 Obnovit', on_click=refresh).classes(
        #     'bg-[#242436] hover:bg-[#34344A] text-[#FFA000] font-bold text-lg px-6 py-2 rounded-lg mb-6 mx-auto block '
        #     'border border-[#3A3A55] shadow-[0_0_12px_rgba(255,160,0,0.25)] hover:shadow-[0_0_20px_rgba(255,160,0,0.45)] '
        #     'transition-all duration-200'
        # )

    # Initial load
    refresh()
