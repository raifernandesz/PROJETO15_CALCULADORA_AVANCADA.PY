# PROJETO 15 — Calculadora Avançada


import math
import flet as ft

def main(page: ft.Page):
    page.title = "🧮 Calculadora Avançada"
    page.theme_mode = "light"
    page.window_width = 400
    page.window_height = 550
    page.padding = 20

    entrada = ft.TextField(label="Digite a expressão", width=360, text_align="right", value="")
    resultado = ft.Text(value="", color="green", size=20, weight="bold")
    historico = ft.Column(scroll="auto", height=150)

    def calcular(e):
        expressao = entrada.value.strip()

        if not expressao:
            resultado.value = "⚠️ Digite algo!"
            page.update()
            return

        try:
            # Operações científicas suportadas
            expressao = expressao.replace("^", "**")
            expressao = expressao.replace("√", "math.sqrt")

            # Permitir o uso de funções matemáticas
            permitido = {
                "math": math,
                "__builtins__": {},
            }

            valor = eval(expressao, permitido)
            resultado.value = f"= {valor}"
            historico.controls.append(ft.Text(f"{expressao} = {valor}", color="gray"))
        except ZeroDivisionError:
            resultado.value = "❌ Erro: divisão por zero!"
        except Exception:
            resultado.value = "❌ Erro: expressão inválida!"
        page.update()

    def limpar(e):
        entrada.value = ""
        resultado.value = ""
        page.update()

    # Criação dos botões numéricos e de operações
    botoes = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"],
        ["(", ")", "^", "√("],
        ["sin(", "cos(", "tan(", "log("],
        ["!", "C", "Histórico", ""],
    ]

    def clique(e):
        valor = e.control.text

        if valor == "=":
            calcular(e)
        elif valor == "C":
            limpar(e)
        elif valor == "Histórico":
            page.dialog = ft.AlertDialog(
                title=ft.Text("📜 Histórico de Cálculos"),
                content=historico,
                actions=[ft.TextButton("Fechar", on_click=lambda e: page.dialog.close())],
            )
            page.dialog.open = True
            page.update()
        elif valor == "!":
            try:
                num = float(entrada.value)
                entrada.value = str(math.factorial(int(num)))
            except:
                resultado.value = "❌ Erro no fatorial!"
            page.update()
        else:
            entrada.value += valor
            page.update()

    grid = ft.Column(spacing=5)
    for linha in botoes:
        row = ft.Row(
            controls=[
                ft.ElevatedButton(
                    text=b,
                    width=80,
                    height=50,
                    on_click=clique,
                    bgcolor="yellow" if b in ["=", "C", "Histórico"] else "#ddd",
                    color="white" if b in ["=", "C", "Histórico"] else "black",
                ) if b != "" else ft.Container(width=80)
                for b in linha
            ],
            alignment="center",
        )
        grid.controls.append(row)

    page.add(
        ft.Column(
            [
                entrada,
                resultado,
                ft.Divider(),
                grid
            ],
            horizontal_alignment="center",
            alignment="center"
        )
    )

ft.app(target=main)