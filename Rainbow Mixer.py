import flet as ft


def main(page: ft.Page):
    page.padding = 20

    
    def update_bg(e):
        val = e.control.value

        if val < 0.33:
            page.bgcolor = "green"
        elif val < 0.66:
            page.bgcolor = "red"
        else:
            page.bgcolor = "blue"

        page.update()

    
    slider = ft.Slider(label="Move from left to right and in the middle", min=0, max=1, value=0, on_change=update_bg )

    page.add(slider)


ft.app(target=main)



