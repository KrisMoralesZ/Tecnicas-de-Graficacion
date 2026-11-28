from ursina import *

app = Ursina()
window.title = 'Mi primera ventana'
window.borderless = False
window.fullscreen = False

mensaje = Text(
    text='Bienvenido',
    origin=(0, 0),
    y=0.25
)

def saludar():
    mensaje.text = 'Hola, estoy aprendiendo Ursina'

Button(
    text='Saludar',
    scale=(0.3, 0.1),
    y=0,
    on_click=saludar
)

Button(
    text='Salir',
    scale=(0.3, 0.1),
    y=-0.2,
    on_click=application.quit
)

app.run()