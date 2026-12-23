import flet as ft


def main(page: ft.Page):
    page.title = "Метод Гауса"
    page.window.resizable = False
    page.window.width = 600
    page.window.height = 500


    initial_coefficients = [
        [1.84, 2.25, 2.58, -6.09],
        [2.32, 2.00, 2.82, -6.96],
        [1.83, 2.06, 2.24, -5.52]
    ]
    n = len(initial_coefficients)
    equation_inputs = []
    result_text = ft.Text("Результат:", size=16)

    def get_header():
        return ft.Column([
            ft.Text('Лабораторна робота №5', size=24, weight=ft.FontWeight.BOLD),
            ft.Text('Студент: Колодницький В.С.', size=18),
            ft.Text('Група: ІО-34', size=18),
            ft.Text('Варіант: №8', size=18),
            ft.Divider()
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    def create_equation_fields():
        equation_inputs.clear()
        input_rows = []
        for i in range(n):
            row_inputs = []
            for j in range(n):
                coeff_value = str(initial_coefficients[i][j]) if j < n else ""
                coeff_field = ft.TextField(label=f"x{j + 1}", value=coeff_value, text_align=ft.TextAlign.RIGHT,
                                           width=80)
                row_inputs.append(coeff_field)
                if j < n - 1:
                    row_inputs.append(ft.Text(" + "))
            const_field = ft.TextField(label="=", value=str(initial_coefficients[i][n]), text_align=ft.TextAlign.RIGHT,
                                       width=80)
            row_inputs.append(const_field)
            equation_inputs.append(row_inputs)
            input_rows.append(ft.Row(row_inputs, alignment=ft.MainAxisAlignment.CENTER))
        return input_rows

    def get_matrix_from_input():
        A = []
        B = []
        for i in range(n):
            row = []
            for j in range(n):
                row.append(float(equation_inputs[i][j * 2].value))
            A.append(row)
            B.append(float(equation_inputs[i][-1].value))
        return A, B

    def gauss_elimination(A, B):
        n = len(A)
        for k in range(n):
            max_row = k
            for i in range(k + 1, n):
                if abs(A[i][k]) > abs(A[max_row][k]):
                    max_row = i

            A[k], A[max_row] = A[max_row], A[k]
            B[k], B[max_row] = B[max_row], B[k]

            pivot = A[k][k]
            for j in range(k, n):
                A[k][j] /= pivot
            B[k] /= pivot

            for i in range(k + 1, n):
                factor = A[i][k]
                for j in range(k, n):
                    A[i][j] -= factor * A[k][j]
                B[i] -= factor * B[k]

        x = [0] * n
        for i in range(n - 1, -1, -1):
            x[i] = B[i]
            for j in range(i + 1, n):
                x[i] -= A[i][j] * x[j]
        return x

    def solve_equations(e):
        try:
            A, B = get_matrix_from_input()
            x = gauss_elimination(A, B)
            result_str = "Результат: " + ", ".join(f"x{i + 1} = {val:.4f}" for i, val in enumerate(x))
            result_text.value = result_str
        except ValueError:
            result_text.value = "Помилка: Некоректний ввід даних."
        except ZeroDivisionError:
            result_text.value = "Помилка: Ділення на нуль."
        except IndexError:
            result_text.value = "Помилка: Недостатньо даних."
        page.update()

    equation_fields = ft.Column(create_equation_fields())
    solve_button = ft.ElevatedButton("Розв'язати", on_click=solve_equations)

    page.add(
        ft.Column([
            get_header(),
            equation_fields,
            ft.Row([solve_button], alignment=ft.MainAxisAlignment.CENTER),
            result_text,
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )


if __name__ == "__main__":
    ft.app(target=main)