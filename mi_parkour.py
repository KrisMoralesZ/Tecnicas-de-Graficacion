from ursina import *
from ursina.prefabs.first_person_controller import (
FirstPersonController
)

app = Ursina()

window.title = 'Mi primer parkour'
window.borderless = False
window.fullscreen = False

suelo = Entity(
model='cube',
color=color.green,
scale=(8, 1, 8),
position=(0, -0.5, 0),
collider='box'
)

plataforma1 = Entity(
model='cube', color=color.azure,
scale=(3, 0.5, 3), position=(0, 0.5, 5),
collider='box'
)

plataforma2 = Entity(
model='cube', color=color.orange,
scale=(3, 0.5, 3), position=(0, 1, 9),
collider='box'
)

plataforma3 = Entity(
model='cube', color=color.red,
scale=(3, 0.5, 3), position=(0, 1.5, 13),
collider='box'
)

jugador = FirstPersonController(
position=(0, 2, 0),
speed=4
)

Sky()

Text(
text='WASD: caminar | Espacio: saltar | R: volver',
x=-0.7, y=0.45, scale=0.9
)

def input(key):
  if key == 'r':
    jugador.position = (0, 2, 0)
    
app.run()