import flet as ft
from views import get_main_view, get_linear_view, get_branching_view, get_cyclic_view
from config import configure_page


def main(page: ft.Page):
    configure_page(page)

    def route_change(route):
        page.views.clear()
        if page.route == "/":
            page.views.append(get_main_view(page))
        elif page.route == "/window1":
            page.views.append(get_linear_view(page))
        elif page.route == "/window2":
            page.views.append(get_branching_view(page))
        elif page.route == "/window3":
            page.views.append(get_cyclic_view(page))
        page.update()

    page.on_route_change = route_change
    page.go(page.route)


ft.app(target=main)
