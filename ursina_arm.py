from ursina import *

app = Ursina()
EditorCamera()  # Hold Right-Click + Drag to orbit camera

# 1. Ground & Base
ground = Entity(model='plane', scale=10, color=color.dark_gray, texture='white_cube', texture_scale=(10, 10))
base = Entity(model='cube', scale=(1.2, 0.3, 1.2), position=(0, 0.15, 0), color=color.gray)

# 2. Shoulder Pivot + Upper Arm (shifted up by half its height so bottom sits on pivot)
shoulder = Entity(parent=base, position=(0, 0.2, 0))
upper_arm = Entity(parent=shoulder, model='cube', scale=(0.25, 2, 0.25), position=(0, 1, 0), color=color.orange)

# 3. Elbow Pivot (placed at top of upper_arm: y=2) + Forearm
elbow = Entity(parent=shoulder, position=(0, 2, 0))
forearm = Entity(parent=elbow, model='cube', scale=(0.2, 1.5, 0.2), position=(0, 0.75, 0), color=color.azure)

wheel = Entity( parent= ground,
    model=Cylinder(resolution=24, radius=0.4, height=0.2),
    position=(0, 0.15, 0),
    color=color.dark_gray,
    rotation_z=90  # Rotates cylinder sideways so it stands like a wheel!
)

# 4. Runs 60 times per second
def update():
    # Rotate base left/right with Left/Right Arrow keys
    if held_keys['left arrow']:
        base.rotation_y -= 60 * time.dt
    if held_keys['right arrow']:
        base.rotation_y += 60 * time.dt

    # Bend shoulder with Up/Down Arrow keys
    if held_keys['up arrow']:
        shoulder.rotation_x += 60 * time.dt
    if held_keys['down arrow']:
        shoulder.rotation_x -= 60 * time.dt

    # Bend elbow with W/S keys
    if held_keys['w']:
        elbow.rotation_x += 60 * time.dt
    if held_keys['s']:
        elbow.rotation_x -= 60 * time.dt

app.run()