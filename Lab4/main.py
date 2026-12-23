import flet as ft
import numpy as np
import matplotlib.pyplot as plt


def main(page: ft.Page):
    page.title = "Метод Ньютона"
    page.window.resizable = False
    page.window.width = 700
    page.window.height = 550

    def get_header():
        return ft.Column([
            ft.Text('Лабораторна робота №4', size=24, weight=ft.FontWeight.BOLD),
            ft.Text('Студент: Колодницький В.С.', size=18),
            ft.Text('Група: ІО-34', size=18),
            ft.Text('Варіант: №8', size=18),
            ft.Divider()
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    def f1(x):
        return np.sin(x + np.pi / 2) ** 2 - (x ** 2 / 4)

    def df1(x):
        return np.sin(2 * x + np.pi) - x / 2

    def f2(x):
        return np.sin(x)

    def df2(x):
        return np.cos(x)

    def tangent_method(x0, e, f, df, max_iter=1000):
        x_prev = x0
        for _ in range(max_iter):
            fx = f(x_prev)
            dfx = df(x_prev)

            if abs(dfx) < 1e-12:
                return None

            x_next = x_prev - fx / dfx

            if abs(x_next - x_prev) < e and abs(f(x_next)) < e:
                return x_next

            x_prev = x_next
        return None

    def find_roots(start, end, e, f, df):
        if start >= end or e <= 0:
            return []

        step = 0.1
        roots = []
        a = start
        while a < end:
            b = a + step
            if b > end:
                b = end
            if f(a) * f(b) <= 0:
                root = tangent_method((a + b) / 2, e, f, df)
                if root is not None and start <= root <= end:
                    if not any(abs(root - r) < e for r in roots):
                        roots.append(root)
            a = b

        return roots

    def calculate_func(e):
        try:
            start = float(initial_interval.value)
            end = float(end_interval.value)
            e = float(accuracy.value)
            selected_function = function_selector.value

            if start >= end:
                text_result.value = "Помилка: Початок має бути меншим за кінець"
            elif e <= 0:
                text_result.value = "Помилка: Точність має бути більшою за 0"
            else:
                if selected_function == "sin(x + π/2)² - x²/4":
                    f_to_use, df_to_use = f1, df1
                elif selected_function == "sin(x)":
                    f_to_use, df_to_use = f2, df2

                roots = find_roots(start, end, e, f_to_use, df_to_use)
                filtered_roots = " ,".join(
                    map(lambda x: f"{x:.6f}", roots)) if roots else 'Коренів не знайдено'
                text_result.value = f"Результат: {filtered_roots}"
        except ValueError:
            text_result.value = "Помилка: Некоректний ввід"
        page.update()

    def show_graphic(e):
        try:
            start = float(initial_interval.value)
            end = float(end_interval.value)
            e = float(accuracy.value)
            selected_function = function_selector.value

            if start >= end or e <= 0:
                text_result.value = "Помилка: Некоректні параметри"
                page.update()
                return

            if selected_function == "sin(x + π/2)² - x²/4":
                f_to_use, df_to_use = f1, df1
            elif selected_function == "sin(x)":
                f_to_use, df_to_use = f2, df2

            roots = find_roots(start, end, e, f_to_use, df_to_use)
            x_values = np.linspace(start, end, 400)
            y_values = f_to_use(x_values)

            plt.figure(figsize=(8, 6))
            plt.plot(x_values, y_values, label=r'$\sin^2(x + \pi/2) - x^2/4$' if selected_function == "sin(x + π/2)² - x²/4" else r'$\sin(x)$')
            plt.axhline(0, color='black', linewidth=0.5)
            plt.axvline(0, color='black', linewidth=0.5)
            plt.grid(True)

            if roots:
                plt.scatter(roots, [f_to_use(x) for x in roots], color='red', label='Корені')

            plt.legend()
            plt.title(r'Графік функції')
            plt.show()
        except ValueError:
            text_result.value = "Помилка: Некоректний ввід"
            page.update()

    initial_interval = ft.TextField(label="Початок", value="0", text_align=ft.TextAlign.RIGHT, width=95)
    end_interval = ft.TextField(label="Кінець", value="2", text_align=ft.TextAlign.RIGHT, width=95)
    accuracy = ft.TextField(label="Точність", value="0.0001", text_align=ft.TextAlign.RIGHT, width=200)
    text_result = ft.Text("Результат:", size=16)

    function_selector = ft.Dropdown(
        label="Вибір функції",
        options=[
            ft.dropdown.Option("sin(x + π/2)² - x²/4"),
            ft.dropdown.Option("sin(x)"),
        ],
        value="sin(x + π/2)² - x²/4",
        width=200
    )

    def make_and_show_buttons():
        calculate_button = ft.ElevatedButton("Розрахувати", width=200, on_click=calculate_func)
        graphic_button = ft.ElevatedButton("Графік", width=200, on_click=show_graphic)

        return ft.Container(
            ft.Column(
                [
                    function_selector,
                    ft.Row([initial_interval, end_interval], alignment=ft.MainAxisAlignment.CENTER),
                    accuracy,
                    calculate_button,
                    graphic_button,
                    text_result,
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            alignment=ft.alignment.center
        )

    page.add(get_header(), make_and_show_buttons())
    page.update()


ft.app(target=main)
