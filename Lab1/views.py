import flet as ft
from handlers import read_data_from_file_linear, calculate_linear_result, calculate_branching_result, \
    read_data_from_file_branching, calculate_cyclic_result, read_data_from_file_cyclic


# Заголовок
def get_header():
    return ft.Column(
        [
            ft.Text("Лабораторна робота №1", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Колодницький В.С.", size=18),
            ft.Text("група ІО-34", size=18),
            ft.Text("Варіант №8", size=18),
            ft.Divider(),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


# Головне меню
def get_main_view(page):
    return ft.View(
        "/",
        [
            get_header(),
            ft.Column(
                [
                    ft.Text("Головне меню", size=20),
                    ft.ElevatedButton("Лінійний алгоритм", on_click=lambda _: page.go("/window1")),
                    ft.ElevatedButton("Розгалужений алгоритм", on_click=lambda _: page.go("/window2")),
                    ft.ElevatedButton("Циклічний алгоритм", on_click=lambda _: page.go("/window3")),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


# Вікно 1 – Лінійний алгоритм
def get_linear_view(page):
    txt_b = ft.TextField(label="Введіть b", text_align=ft.TextAlign.RIGHT, width=150)
    txt_c = ft.TextField(label="Введіть c", text_align=ft.TextAlign.RIGHT, width=150)
    result_text = ft.Text("Результат: ", size=20, weight=ft.FontWeight.BOLD)

    # Функція для обчислення на основі введених або зчитаних даних
    def calculate_from_input_linear(e):
        try:
            b = float(txt_b.value)
            c = float(txt_c.value)

            if b > 0 and c > 0:
                result = calculate_linear_result(b, c)
                result_text.value = result
            else:
                result_text.value = "Помилка: числа мають бути додатними!"
        except ValueError:
            result_text.value = "Помилка: введіть числа!"

        page.update()

    # Функція для обчислення на основі зчитаних даних з файлу
    def calculate_from_file_linear(e):
        b, c = read_data_from_file_linear()
        if b is not None and c is not None:
            result = calculate_linear_result(b, c)
            result_text.value = result
        else:
            result_text.value = "Помилка: не вдалося зчитати дані з файлу."

        page.update()

    return ft.View(
        "/window1",
        [
            ft.Column(
                [
                    ft.Text("Лінійний алгоритм", size=24, weight=ft.FontWeight.BOLD),
                    ft.Image(src="linear.png", width=200, height=100),
                    txt_b,
                    txt_c,
                    ft.ElevatedButton("Обчислити вручну", height=50, width=150, on_click=calculate_from_input_linear),
                    ft.ElevatedButton("Зчитати з файлу", height=50, width=150, on_click=calculate_from_file_linear),
                    result_text,
                    ft.ElevatedButton("Назад", on_click=lambda _: page.go("/")),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


# Вікно 2 – Розгалужений алгоритм
def get_branching_view(page):
    txt_x = ft.TextField(label="Введіть x", text_align=ft.TextAlign.RIGHT, width=150)
    txt_a = ft.TextField(label="Введіть a", text_align=ft.TextAlign.RIGHT, width=150)
    txt_b = ft.TextField(label="Введіть b", text_align=ft.TextAlign.RIGHT, width=150)
    result_text = ft.Text("Результат: ", size=20, weight=ft.FontWeight.BOLD)

    def calculate_from_input_branching(e):
        try:
            x = float(txt_x.value)
            a = float(txt_a.value)
            b = float(txt_b.value)
            result = calculate_branching_result(x, a, b)
            result_text.value = result
        except ValueError:
            result_text.value = "Помилка: введіть числа!"

        page.update()

    def calculate_from_file_branching(e):
        x, a, b = read_data_from_file_branching()
        if x is not None and a is not None and b is not None:
            result = calculate_branching_result(x, a, b)
            result_text.value = result
        else:
            result_text.value = "Помилка: не вдалося зчитати дані з файлу."

        page.update()

    return ft.View(
        "/window2",
        [
            ft.Column(
                [
                    ft.Text("Розгалужений алгоритм", size=24, weight=ft.FontWeight.BOLD),
                    ft.Image(src="branching.png", width=200, height=100),
                    txt_x,
                    txt_a,
                    txt_b,
                    ft.ElevatedButton("Обчислити вручну", height=50, width=150,
                                      on_click=calculate_from_input_branching),
                    ft.ElevatedButton("Зчитати з файлу", height=50, width=150,
                                      on_click=calculate_from_file_branching),
                    result_text,
                    ft.ElevatedButton("Назад", on_click=lambda _: page.go("/")),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


# Вікно 3 – Циклічний алгоритм
def get_cyclic_view(page):
    txt_j = ft.TextField(label="Введіть j", text_align=ft.TextAlign.RIGHT, width=150)
    txt_i = ft.TextField(label="Введіть i", text_align=ft.TextAlign.RIGHT, width=150)
    txt_n = ft.TextField(label="Введіть n", text_align=ft.TextAlign.RIGHT, width=150)
    result_text = ft.Text("Результат: ", size=20, weight=ft.FontWeight.BOLD)

    def calculate_from_input_cyclic(e):
        try:
            j = float(txt_j.value)
            i = float(txt_i.value)
            n = float(txt_n.value)

            if j.is_integer() and i.is_integer() and n.is_integer():
                j, i, n = int(j), int(i), int(n)
                result = calculate_cyclic_result(j, i, n)
                result_text.value = result
            else:
                result_text.value = "Помилка: Числа мають бути цілими!"
        except ValueError:
            result_text.value = "Помилка: введіть коректні числа!"

        page.update()

    def calculate_from_file_cyclic(e):
        j, i, n = read_data_from_file_cyclic()
        if j is not None and i is not None and n is not None:
            result = calculate_cyclic_result(j, i, n)
            result_text.value = result
        else:
            result_text.value = "Помилка: не вдалося зчитати дані з файлу."

        page.update()

    return ft.View(
        "/window3",
        [
            ft.Column(
                [
                    ft.Text("Циклічний алгоритм", size=24, weight=ft.FontWeight.BOLD),
                    ft.Image(src="cyclic.png", width=200, height=100),
                    txt_j,
                    txt_i,
                    txt_n,
                    ft.ElevatedButton("Обчислити вручну", height=50, width=150,
                                      on_click=calculate_from_input_cyclic),
                    ft.ElevatedButton("Зчитати з файлу", height=50, width=150,
                                      on_click=calculate_from_file_cyclic),
                    result_text,
                    ft.ElevatedButton("Назад", on_click=lambda _: page.go("/")),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
