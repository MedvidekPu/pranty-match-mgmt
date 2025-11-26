from nicegui import ui
from context.database import get_history, delete_match

def history_page():

    # Set full dark nerdy background
    ui.query('body').style('background-color: #0A0A0F; color: white;')

        # --- CENTERED HEADER ---
    with ui.column().classes('w-full items-center justify-center mt-10 mb-8'):
        ui.label('🏆 Historie zápasů 🏆').classes(
            'text-5xl font-extrabold text-[#FF7F11] '
            'drop-shadow-[0_0_15px_#FF7F11] text-center'
        )

    # Centered container
    container = ui.column().classes(
        'items-center gap-4 w-full max-w-5xl mx-auto px-4'
    )

    def refresh_history():
        container.clear()
        rows = get_history(1000)

        if not rows:
            ui.label('Žádné záznamy.').classes(
                'text-xl text-white/70 text-center mt-6'
            )
            return

        for r in rows:
            t1, t2 = r['team1'], r['team2']
            p1, p2 = r['points1'], r['points2']

            color1 = 'lime' if p1 > p2 else 'red' if p1 < p2 else 'white'
            color2 = 'lime' if p2 > p1 else 'red' if p2 < p1 else 'white'

            with container:

                with ui.row().classes(
                    'w-full items-center justify-center p-5 rounded-lg bg-[#13131A] border border-[#2A2A33] '
                    'shadow-[0_0_15px_rgba(255,127,17,0.15)] hover:shadow-[0_0_25px_rgba(255,127,17,0.4)] '
                    'transition-all duration-200'
                ):
                    # Left block: fixed width
                    with ui.column().classes('w-1/3 text-right display: inline'):
                        ui.markdown(f"**{t1} — {p1}**").style(f"color: {color1}; font-size: 1.4rem;")

                    # Swords in center
                    ui.label("⚔️").classes(
                        "text-3xl mx-4 drop-shadow-[0_0_5px_#FF7F11]"
                    )

                    # Right block: fixed width
                    with ui.column().classes('w-1/3 text-right'):
                        ui.markdown(f"**{p2} — {t2}**").style(f"color: {color2}; font-size: 1.4rem;")

                    # Delete button stays at the far right
                    def make_delete(match_id_local=r['id']):
                        def delete():
                            delete_match(match_id_local)
                            refresh_history()
                        return delete

                    ui.button(
                        '🗑️ Smazat',
                        on_click=make_delete()
                    ).classes(
                        'bg-red-700 hover:bg-red-800 text-white font-bold '
                        'px-4 py-2 rounded-lg ml-4 border border-red-900 '
                        'shadow-[0_0_10px_rgba(255,0,0,0.4)] hover:shadow-[0_0_18px_rgba(255,0,0,0.7)] '
                        'transition-all duration-150'
                    )


    # Refresh / reload button
    # ui.button('🔄 Obnovit', on_click=refresh_history).classes(
    #     'bg-[#242436] hover:bg-[#34344A] text-[#FFA000] font-bold text-lg'
    #     ' px-6 py-3 rounded-lg mb-6 mx-auto block'
    #     ' border border-[#3A3A55]'
    #     ' shadow-[0_0_12px_rgba(255,160,0,0.25)]'
    #     ' hover:shadow-[0_0_20px_rgba(255,160,0,0.45)]'
    #     ' transition-all duration-200'
    # )

    refresh_history()
