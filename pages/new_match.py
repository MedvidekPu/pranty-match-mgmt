from nicegui import ui
from context.database import add_match
from helpers import notify_success, notify_error
from styles import head_css


games = ["Battlefield 4", "Counter Strike Source", "Wreckfest", "Age of Empires 3"]
current_teams = ["1:11", "Starý Abstinující Smažky", "Tejden Nemytej Tubus", "LANzer PRanty Division"]

def new_match_page():

    ui.add_head_html("""
<style>
/* Input field (default) */
.custom-select .q-field__native,
.custom-select .q-item__label {
    color: white !important;
}

/* Input field when focused/opened */
.custom-select.q-field--focused .q-field__native,
.custom-select.q-field--focused .q-item__label,
.custom-select.q-field--highlighted .q-field__native {
    color: white !important;  /* keep text readable on dark field */
}

/* Dropdown menu */
.q-menu {
    background-color: white !important;  /* white menu background */
}

/* Items inside dropdown */
.q-menu .q-item__label {
    color: black !important;  /* black text in dropdown */
}

/* Highlighted item in dropdown */
.q-item.q-item--active,
.q-item:hover {
    background-color: #FF7F11 !important;  /* LAN-party highlight */
    color: black !important;
}
</style>

    """)


    # Dark background for whole page
    ui.query('body').style('background-color: #0A0A0F; color: white;')

        # --- CENTERED HEADER ---
    with ui.column().classes('w-full items-center justify-center mt-10 mb-8'):
        ui.label('🎮 Nový zápas 🎮').classes(
            'text-5xl font-extrabold text-[#FF7F11] '
            'drop-shadow-[0_0_15px_#FF7F11] text-center'
        )





    # Main container
    with ui.column().classes('gap-6 w-full max-w-4xl mx-auto px-6'):

        # GAME SELECT
        ui.label("Vyber hru").classes('text-lg text-[#FFA000] font-bold')

        game_select = ui.select(
            games,
            value=games[0],
        ).props('outlined').classes(
            'custom-select w-full bg-[#13131A] text-white border border-[#30303F] '
            'hover:border-[#FFA000] transition-all duration-200'
        )


        # IP ADDRESS
        ui.label("IP adresa serveru").classes('text-lg text-[#FFA000] font-bold')
        ip_input = ui.input(
            placeholder="např. 192.168.1.55"
        ).props('outlined').classes(
            'custom-select w-full bg-[#13131A] text-white border border-[#30303F] '
            'hover:border-[#FFA000] transition-all duration-200'
        )

        # TEAMS
        ui.label("Týmy").classes('text-lg text-[#FFA000] font-bold')
        with ui.row().classes('gap-4 w-full'):
            team1 = ui.select(
                current_teams,
                value=current_teams[0]
            ).props('outlined').classes(
                'custom-select w-full bg-[#13131A] text-white border border-[#30303F] '
                'hover:border-[#FFA000]'
            )

            team2 = ui.select(
                current_teams,
                value=current_teams[0]
            ).props('outlined').classes(
                'custom-select w-full bg-[#13131A] text-white border border-[#30303F] '
                'hover:border-[#FFA000]'
            )

        # # POINTS
        # ui.label("Body").classes('text-lg text-[#FFA000] font-bold')
        # with ui.row().classes('gap-4 w-full'):
        #     p1 = ui.select(
        #         [0, 0.5, 1, 2], label='Body Tým 1', value=0
        #     ).props('outlined').classes(
        #         'w-full bg-[#13131A] text-white border border-[#30303F] hover:border-[#FFA000]'
        #     )

        #     p2 = ui.select(
        #         [0, 0.5, 1, 2], label='Body Tým 2', value=0
        #     ).props('outlined').classes(
        #         'w-full bg-[#13131A] text-white border border-[#30303F] hover:border-[#FFA000]'
        #     )

        # SUBMIT
        def submit():
            g = game_select.value
            ip = ip_input.value.strip()
            t1 = team1.value
            t2 = team2.value

            # try:
            #     v1 = float(p1.value)
            #     v2 = float(p2.value)
            # except Exception:
            #     notify_error('Zadej body pro oba týmy (0, 0.5, 1, 2).')
            #     return

            if not g or not ip or not t1 or not t2 or t1 == t2:
                notify_error('Vyplň všechny údaje a různé týmy.')
                return

            add_match(g, ip, t1, t2, 0,0)
            notify_success('Výsledek uložen.')

        # BUTTONS
        with ui.row().classes('gap-6 mt-6 justify-center'):

            ui.button('Vytvořit zápas', on_click=submit).classes(
                'bg-[#FF7F11] hover:bg-[#FF9F31] text-black font-extrabold '
                'px-6 py-3 rounded-lg text-lg shadow-[0_0_15px_#FF7F11] '
                'hover:shadow-[0_0_25px_#FF7F11] transition-all duration-200'
            )

            ui.link('⬅️ Zpět na tabulku', '/').classes(
                'bg-[#242436] hover:bg-[#34344A] text-[#FFA000] font-bold '
                'px-6 py-3 rounded-lg text-lg border border-[#3A3A55] '
                'shadow-[0_0_12px_rgba(255,160,0,0.25)] '
                'hover:shadow-[0_0_20px_rgba(255,160,0,0.45)] '
                'transition-all duration-200'
            )
