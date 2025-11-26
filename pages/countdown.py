from nicegui import ui
import asyncio

def create_countdown(seconds: int = 10):
    is_running = False

    # Fullscreen container (truly fullscreen!)
    with ui.column().classes(
        'items-center justify-center h-screen w-screen gap-16 bg-[#2E003E]'
    ):
        
        # Countdown number
        label = ui.label('Ready?').classes(
            'font-extrabold text-[15vw] md:text-[10vw] text-center text-[#FFA000]'
        )
        #.style('text-shadow: 0 0 20px #FFA000, 0 0 40px #FFA000;')

        # Buttons center row
        with ui.row().classes('gap-8'):

            # Start button
            def start_countdown():
                nonlocal is_running
                if is_running:
                    return
                is_running = True
                asyncio.create_task(countdown_loop())

            ui.button('Start', on_click=start_countdown).classes(
                'bg-green-600 text-white px-8 py-4 rounded text-xl'
            )

            # Back to standings
            ui.link('Zpět na tabulku', '/').classes(
                'bg-gray-600 text-white px-8 py-4 rounded text-xl'
            )

            # Cancel
            def cancel():
                nonlocal is_running
                is_running = False
                label.set_text('Cancelled')

            ui.button('Zrušit', on_click=cancel).classes(
                'bg-red-600 text-white px-8 py-4 rounded text-xl'
            )

    async def countdown_loop():
        nonlocal is_running
        for i in range(seconds, -1, -1):
            if not is_running:
                return
            label.set_text(str(i) if i > 0 else 'START!')
            await asyncio.sleep(1)
        label.set_text('START!')
