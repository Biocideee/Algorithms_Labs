import flet as ft
from random import randint
from matplotlib import pyplot as plt
import numpy as np


def main(page: ft.Page):
    page.title = "Лабораторна робота №2"
    page.window.resizable = False
    page.window.width = 700
    page.window.height = 500

    list_of_elements = []
    operations = 0

    def get_header():
        return ft.Column(
            [
                ft.Text("Лабораторна робота №2", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Студент: Колодницький В.С.", size=18),
                ft.Text("Група: ІО-34", size=18),
                ft.Text("Варіант: №8", size=18),
                ft.Divider()
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )

    def get_elements():
        nonlocal list_of_elements

        amount_of_elements = ft.TextField(label="Кількість елементів", text_align=ft.TextAlign.RIGHT, width=200)
        list_view = ft.ListView(spacing=10, auto_scroll=True)

        def create_array(e):
            nonlocal list_of_elements
            try:
                amount_of_elements_value = int(amount_of_elements.value)
                list_of_elements = [randint(-10000, 10000) for _ in range(amount_of_elements_value)]

                list_view.controls.clear()
                list_view.controls.extend(ft.Text(str(el)) for el in list_of_elements)

                page.update()
            except ValueError:
                print("Введіть коректне число!")

        def heapify(arr, n, i):
            nonlocal operations
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and arr[left] > arr[largest]:
                largest = left
                operations += 1
            if right < n and arr[right] > arr[largest]:
                largest = right
                operations += 1

            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                operations += 3
                heapify(arr, n, largest)

        def heap_sort(arr):
            nonlocal operations
            n = len(arr)
            for i in range(n // 2 - 1, -1, -1):
                heapify(arr, n, i)
            for i in range(n - 1, 0, -1):
                arr[i], arr[0] = arr[0], arr[i]
                operations += 3
                heapify(arr, i, 0)

        def sort_btn_clicked(e):
            nonlocal list_of_elements
            if list_of_elements:
                numbers = list_of_elements[:]
                heap_sort(numbers)
                list_of_elements = numbers

                list_view.controls.clear()
                list_view.controls.extend(ft.Text(str(num)) for num in list_of_elements)

                page.update()

        def plot_graph(e):
            nonlocal list_of_elements, operations
            sizes = []
            operations_counts = []

            for size in range(1, len(list_of_elements) + 1):
                arr = list_of_elements[:size]

                operations = 0
                heap_sort(arr)

                sizes.append(size)
                operations_counts.append(operations)

            step = 10
            filtered_sizes = [size for size in sizes if size % step == 0]
            filtered_operations = [operations_counts[i] for i, size in enumerate(sizes) if size % step == 0]

            theoretical_operations = [size * np.log2(size) for size in filtered_sizes]

            scaling_factor = max(filtered_operations) / max(theoretical_operations)
            theoretical_operations = [t * scaling_factor for t in theoretical_operations]

            plt.figure(figsize=(8, 5))

            plt.plot(filtered_sizes, filtered_operations, marker="o", linestyle="-", color="b",
                     label="Heap Sort")

            plt.plot(filtered_sizes, theoretical_operations, linestyle="--", color="r",
                     label="Теоретична O(n log n)")

            plt.xlabel("Кількість елементів")
            plt.ylabel("Кількість операцій")
            plt.title("Порівняння реальної та теоретичної кількості операцій сортування")
            plt.legend()
            plt.grid()

            plt.show()

        def read_from_file(e):
            nonlocal list_of_elements
            try:
                with open("elements.txt", "r") as file:
                    line = file.readline().strip()
                    if line:
                        elements_str = line.split(",")
                        list_of_elements = [int(element.strip()) for element in elements_str]
                        list_view.controls.clear()
                        list_view.controls.extend(ft.Text(str(el)) for el in list_of_elements)
                    else:
                        print("Файл elements.txt пустий.")

            except FileNotFoundError:
                print("Файл elements.txt не знайдено.")
            except ValueError:
                print("Помилка: Некоректний формат чисел у файлі.")
            except Exception as e:
                print(f"Помилка: {e}")

            page.update()

        elements_container = ft.Container(
            content=ft.Column(
                [
                    amount_of_elements,
                    ft.ElevatedButton("Створити", width=200, on_click=create_array),
                    ft.ElevatedButton("Сортувати", width=200, on_click=sort_btn_clicked),
                    ft.ElevatedButton("Зчитати з файлу", width=200, on_click=read_from_file),
                    ft.ElevatedButton("Графік", width=200, on_click=plot_graph),
                    ft.ElevatedButton("Вручну", width=200, on_click=lambda _: go_to_input()),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            alignment=ft.alignment.center
        )

        list_container = ft.Container(
            content=list_view,
            width=200,
            padding=10,
            border=ft.border.all(1)
        )

        return ft.Row([elements_container, list_container], alignment=ft.MainAxisAlignment.CENTER, expand=True)

    def input_array():
        input_elements = ft.TextField(label="Введіть елемент", width=200)

        def save_to_file(e):
            try:
                with open("elements.txt", "w") as file:
                    file.write(input_elements.value.strip())
                print("Дані успішно збережено у файл.")
            except Exception as err:
                print(f"Помилка запису у файл: {err}")

        return ft.View(
            "/input",
            [
                ft.Column(
                    [
                        ft.Text("Введіть елементи через кому, наприклад: 12, -7, 111"),
                        input_elements,
                        ft.ElevatedButton("Зберегти у файл", on_click=save_to_file),
                        ft.ElevatedButton("Назад", on_click=lambda _: go_home()),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def go_to_input():
        page.route = "/input"
        page.views.append(input_array())
        page.update()

    def go_home():
        page.route = "/"
        page.views.pop()
        page.update()

    def route_changed(e):
        page.views.clear()
        if page.route == "/input":
            page.views.append(input_array())
        else:
            page.views.append(ft.View("/", [get_header(), get_elements()]))
        page.update()

    page.on_route_change = route_changed
    page.views.append(ft.View("/", [get_header(), get_elements()]))
    page.update()


ft.app(target=main)
