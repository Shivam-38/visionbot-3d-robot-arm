from ursina import *

app = Ursina()
EditorCamera() 

rover = Entity(position=(0, 0.5, 0))

Entity(model='plane', scale=10, color=color.dark_gray, texture='white_cube', texture_scale=(10, 10))
base = Entity(parent=rover,  model='cube', scale=(2, 0.4, 3),  color=color.gray)

wheel_pivot_frontleft = Entity(parent=rover, position=(-1.15, -0.1, 1 ))

wheel = Entity(parent= wheel_pivot_frontleft,
    model=Cylinder(resolution=24, radius=0.4, height=0.2),
    position=(0,0,0),
    color=color.dark_gray,
    rotation_z=90 
    
)




shoulder = Entity(parent=base, position=(0, 0.2, 0))
upper_arm = Entity(parent=shoulder, model='cube', scale=(0.25, 2, 0.25), position=(0, 1, 0), color=color.orange)


elbow = Entity(parent=shoulder, position=(0, 2, 0))
forearm = Entity(parent=elbow, model='cube', scale=(0.2, 1.5, 0.2), position=(0, 0.75, 0), color=color.azure)

wheel = Entity( parent= base,
    model=Cylinder(resolution=24, radius=0.4, height=0.2),
    position=(0, 0.15, 0),
    color=color.dark_gray,
    rotation_z=90  
)


def update():
  
    if held_keys['left arrow']:
        base.rotation_y -= 60 * time.dt
    if held_keys['right arrow']:
        base.rotation_y += 60 * time.dt

   
    if held_keys['up arrow']:
        shoulder.rotation_x += 60 * time.dt
    if held_keys['down arrow']:
        shoulder.rotation_x -= 60 * time.dt

    
    if held_keys['0']:
        elbow.rotation_x += 60 * time.dt
    if held_keys['1']:
        elbow.rotation_x -= 60 * time.dt

app.run()