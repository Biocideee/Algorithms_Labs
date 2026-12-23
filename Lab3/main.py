import flet as ft
import numpy as np
from numpy import cos, sin
import matplotlib.pyplot as plt

def main(page: ft.Page):
    page.title = 'Лабораторна робота №3'
    page.window.resizable = False
    page.window.width = 800
    page.window.height = 660

    def get_header():
        return ft.Column([
            ft.Text('Лабораторна робота №3', size=24, weight=ft.FontWeight.BOLD),
            ft.Text('Студент: Колодницький В.С.', size=18),
            ft.Text('Група: ІО-34', size=18),
            ft.Text('Варіант: №8', size=18),
            ft.Divider()
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    n_value = ft.TextField(label='Введіть кількість n', text_align=ft.TextAlign.RIGHT, width=180)
    a_value = ft.TextField(label='a', text_align=ft.TextAlign.RIGHT, width=85)
    b_value = ft.TextField(label='b', text_align=ft.TextAlign.RIGHT, width=85)
    function_selector = ft.Dropdown(
        label="Оберіть функцію",
        options=[
            ft.dropdown.Option("cos(x + cos(x)³)"),
            ft.dropdown.Option("sin(x)")
        ],
        width=180,
        value="cos(x + cos(x)³)"
    )
    interpolation_result_text = ft.Text("Інтерпольоване:")
    original_result_text = ft.Text("Оригінальне:")
    error_result_text = ft.Text("Похибка:")

    calculated_x_nodes = []
    calculated_y_nodes = []
    calculated_x = 1
    table_data = []

    def lagrange_interpolation(x, x_nodes, y_nodes):
        result = 0
        n = len(x_nodes)
        for i in range(n):
            term = 1
            for j in range(n):
                if i != j:
                    term *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
            result += y_nodes[i] * term
        return result

    def calculate_function(e):
        nonlocal calculated_x_nodes, calculated_y_nodes, calculated_x, table_data
        try:
            n = int(n_value.value)
            a = float(a_value.value)
            b = float(b_value.value)
        except ValueError:
            page.snack_bar = ft.SnackBar(ft.Text("Введіть коректні значення!"))
            page.snack_bar.open = True
            page.update()
            return

        h = (b - a) / n
        calculated_x_nodes = [round(a + h * i, 2) for i in range(n + 1)]
        if function_selector.value == "sin(x)":
            calculated_y_nodes = [sin(xi) for xi in calculated_x_nodes]
            exact_value = sin(calculated_x)
        else:
            calculated_y_nodes = [cos(xi + cos(xi) ** 3) for xi in calculated_x_nodes]
            exact_value = cos(calculated_x + cos(calculated_x) ** 3)

        interp_value = lagrange_interpolation(calculated_x, calculated_x_nodes, calculated_y_nodes)
        error_value = abs(exact_value - interp_value)

        interpolation_result_text.value = f"Інтерпольоване: {interp_value:.5f}"
        original_result_text.value = f"Оригінальне: {exact_value:.5f}"
        error_result_text.value = f"Похибка: {error_value:.5f}"

        table_data = []
        interpolations = [lagrange_interpolation(calculated_x, calculated_x_nodes[:i + 1], calculated_y_nodes[:i + 1]) for i in range(n)]
        delta = [interpolations[i] - interpolations[i + 1] for i in range(n - 1)]
        delta_exact = [interpolations[i] - exact_value for i in range(n - 1)]
        k = [1 - delta_exact / delta if delta != 0 else 0.0 for delta, delta_exact in zip(delta, delta_exact)]

        for i in range(n - 1):
            table_data.append([
                ft.DataCell(ft.Text(str(i + 1))),
                ft.DataCell(ft.Text(f'{delta[i]:.2e}')),
                ft.DataCell(ft.Text(f'{delta_exact[i]:.2e}')),
                ft.DataCell(ft.Text(f'{k[i]:.4f}'))
            ])

        page.update()

    def show_table_window(e):
        table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("n")),
                ft.DataColumn(ft.Text("Δn")),
                ft.DataColumn(ft.Text("Δn(exact)")),
                ft.DataColumn(ft.Text("k"))
            ],
            rows=[ft.DataRow(cells=row) for row in table_data]
        )

        page.views.append(
            ft.View(
                '/table',
                [
                    ft.ElevatedButton('Назад', on_click=lambda _: page.go('/')),
                    ft.Container(content=table, alignment=ft.alignment.center)
                ]
            )
        )
        page.go('/table')

    def show_graphic_window(e):
        if not calculated_x_nodes or not calculated_y_nodes:
            page.snack_bar = ft.SnackBar(ft.Text("Спочатку натисніть 'Розрахувати'!"))
            page.snack_bar.open = True
            page.update()
            return

        a, b = calculated_x_nodes[0], calculated_x_nodes[-1]
        x_values = np.linspace(a, b, 100)
        if function_selector.value == "sin(x)":
            y_exact = np.sin(x_values)
        else:
            y_exact = np.cos(x_values + np.cos(x_values) ** 3)
        y_interpolated = [lagrange_interpolation(x, calculated_x_nodes, calculated_y_nodes) for x in x_values]

        fig, ax = plt.subplots()
        ax.plot(x_values, y_exact, label='Оригінальна функція', linestyle='--', color='gray')
        ax.plot(x_values, y_interpolated, label='Інтерпольована функція', color='blue')
        ax.scatter(calculated_x_nodes, calculated_y_nodes, color='red', label='Вузли інтерполяції')
        ax.legend()
        ax.set_title("Графік інтерполяції Лагранжа")

        plt.show()

    def show_error_graphic_window(e):
        if not calculated_x_nodes or not calculated_y_nodes:
            page.snack_bar = ft.SnackBar(ft.Text("Спочатку натисніть 'Розрахувати'!"))
            page.snack_bar.open = True
            page.update()
            return

        a, b = calculated_x_nodes[0], calculated_x_nodes[-1]
        x_values = np.linspace(a, b, 100)
        if function_selector.value == "sin(x)":
            y_exact = np.sin(x_values)
        else:
            y_exact = np.cos(x_values + np.cos(x_values) ** 3)

        start_degree = max(1, int(n_value.value) - 9)
        degrees = range(start_degree, int(n_value.value) + 1)

        fig, ax = plt.subplots()
        for degree in degrees:
            x_nodes = np.linspace(a, b, degree + 1)
            y_nodes = np.sin(x_nodes) if function_selector.value == "sin(x)" else np.cos(x_nodes + np.cos(x_nodes) ** 3)
            y_interpolated = np.array([lagrange_interpolation(x, x_nodes, y_nodes) for x in x_values])
            errors = np.abs(y_exact - y_interpolated)
            ax.plot(x_values, errors, label=f'n={degree}')

        ax.set_title('Графік похибки інтерполяції')
        ax.set_xlabel('x')
        ax.set_ylabel('Похибка')
        ax.legend()
        plt.show()

    def route_change(e):

        page.views.clear()

        main_view = ft.View(
            '/',
            [
                get_header(),
                ft.Container(
                    ft.Column([
                        n_value,
                        ft.Row([a_value, b_value], alignment=ft.MainAxisAlignment.CENTER),
                        function_selector,
                        ft.ElevatedButton('Розрахувати', width=180, on_click=calculate_function),
                        ft.ElevatedButton('Графік інтерполяції', width=180, on_click=show_graphic_window),
                        ft.ElevatedButton('Графік похибки', width=180, on_click=show_error_graphic_window),
                        ft.ElevatedButton('Показати Таблицю', width=180, on_click=show_table_window),
                        interpolation_result_text,
                        original_result_text,
                        error_result_text,
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    alignment=ft.alignment.center
                ),
            ]
        )

        page.views.append(main_view)

        if page.route == '/table':
            show_table_window(None)

        page.update()

    page.on_route_change = route_change
    page.go('/')

ft.app(target=main)