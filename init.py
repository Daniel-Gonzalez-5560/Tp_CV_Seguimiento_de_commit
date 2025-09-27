# Importamos Flet
import flet as ft

# Creamos una clase para el formulario
class FormularioApp:
    def __init__(self):
        # Campos de texto para que el usuario ingrese datos
        self.nombre = ft.TextField(label="Nombre", width=300, border_radius=10, bgcolor="#D291BC")
        self.correo = ft.TextField(label="Correo", width=300, border_radius=10, bgcolor="#D291BC")
        self.telefono = ft.TextField(label="Teléfono", width=300, border_radius=10, bgcolor="#D291BC")
        self.asunto = ft.TextField(label="Asunto *", width=300, border_radius=10, bgcolor="#D291BC")
        self.mensaje = ft.TextField(
            label="Mensaje *", 
            width=300, 
            multiline=True, 
            min_lines=4, 
            border_radius=10,
            bgcolor="#7412C5"
        )
        
        # Texto donde se mostrará el resultado
        self.resultado = ft.Text(value="", size=16, color="black")

    # Función que se ejecuta cuando se presiona el botón "Enviar"
    def enviar_datos(self, e):
        # Validamos campos obligatorios
        if not self.asunto.value or not self.mensaje.value:
            self.page.snack_bar = ft.SnackBar(ft.Text("⚠️ Asunto y Mensaje son obligatorios."))
            self.page.snack_bar.open = True
        else:
            self.resultado.value = (
                f"Nombre: {self.nombre.value}\n"
                f"Correo: {self.correo.value}\n"
                f"Teléfono: {self.telefono.value}\n"
                f"Asunto: {self.asunto.value}\n"
                f"Mensaje: {self.mensaje.value}"
            )
            self.page.snack_bar = ft.SnackBar(ft.Text("✅ Datos enviados con éxito!"))
            self.page.snack_bar.open = True

        # Limpiamos los campos después de enviar
        self.nombre.value = ""
        self.correo.value = ""
        self.telefono.value = ""
        self.asunto.value = ""
        self.mensaje.value = ""
        self.page.update()

    # Función principal que crea la interfaz
    def main(self, page: ft.Page):
        self.page = page  # Guardamos la referencia a la página
        self.page.title = "Formulario Básico con Flet"
        self.page.bgcolor = "#D271BD"  
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        # Botón que ejecuta enviar_datos cuando se hace clic
        boton = ft.ElevatedButton(
            text="Enviar", 
            on_click=self.enviar_datos,
            bgcolor="#00C9A7",
            color="white",
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=20))
        )

        titulo = ft.Text("📋 Formulario de Contacto", size=24, weight="bold", color="purple")

        # Agregamos todos los elementos a la página en una columna
        self.page.add(
            ft.Column(
                controls=[
                    titulo,
                    self.nombre,
                    self.correo,
                    self.telefono,
                    self.asunto,
                    self.mensaje,
                    boton,
                    self.resultado
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15
            )
        )

# Arrancamos la aplicación en el navegador
if __name__ == "__main__":
    app = FormularioApp()
    ft.app(target=app.main, view=ft.WEB_BROWSER)