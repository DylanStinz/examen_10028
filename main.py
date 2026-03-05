import flet as ft

def main(page: ft.Page):
    page.title = "Ficha alumno"

    titulo = ft.Text(
        value="Formulario de Registro de Ficha",
        size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLACK
    )

    nombre = ft.TextField(
        label="Nombre del alumno",
        hint_text="Ingrese el nombre",
        border=ft.InputBorder.OUTLINE,
        filled=True,
        
    )

    correo = ft.TextField(
        label="Ingrese el correo",
        hint_text="Ingrese el correo",
        border=ft.InputBorder.OUTLINE,
        filled=True,
        
    )

    taller = ft.Dropdown(
        label="Taller de interés",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas")
        ]
    )
    slider = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        value=3,
        label="{value}"
    )
    pago = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="pago completo", label="Pago completo"),
            ft.Radio(value="pago cuotas", label="Pago por cuotas")
        ]),
        on_change=lambda e: print(f"Seleccionado: {e.control.value}")
    )
    resumen = ft.Text(
        value="",
        size=16,
        color=ft.Colors.BLUE_900
    )
    def mostrar_resumen(e):
        resumen.value = f"""
            Nombre: {nombre.value}
            Correo: {correo.value}
            Taller: {taller.value}
            Nivel de experiencia: {slider.value}
            Tipo de pago: {pago.value}
            """
        page.update()

    boton = ft.Button(
        content=ft.Text("Mostrar resumen"),
        on_click=mostrar_resumen
    )
    
    page.add(
        titulo,
        nombre,
        correo,
        taller,
        pago,
        slider,
        boton,
        ft.Divider(),
        ft.Text("Resumen del registro:", size=20, weight=ft.FontWeight.BOLD),
        resumen
        
    )

if __name__ == "__main__":
    ft.app(target=main)