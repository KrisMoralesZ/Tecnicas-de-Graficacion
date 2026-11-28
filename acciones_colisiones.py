from ursina import *

app = Ursina()

window.title = 'Acciones, eventos y colisiones'
window.borderless = False
window.fullscreen = False

jugador = Entity(
model='cube',
color=color.azure,
position=(-3, 0, 0),
collider='box'
)

objetivo = Entity(
model='cube',
color=color.orange,
position=(2, 0, 0),
collider='box'
)

mensaje = Text(
text='Usa A y D para mover el cubo',
origin=(0, 0),
y=0.35
)

def update():
  if held_keys['a']:
    jugador.x -= 2 * time.dt
  if held_keys['d']:
    jugador.x += 2 * time.dt

  if jugador.intersects(objetivo).hit:
    objetivo.color = color.green
    mensaje.text = 'Los cubos se estan tocando'
  else:
    objetivo.color = color.orange
    mensaje.text = 'Usa A y D para mover el cubo'

def input(key):
  if key == 'r':
    jugador.x = -3

app.run()