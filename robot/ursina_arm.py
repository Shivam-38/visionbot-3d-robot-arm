from ursina import *

app = Ursina()
EditorCamera()

rover = Entity(position=(0, 0.5, 0))


Entity(model='plane', scale=50, color=color.dark_gray, texture='white_cube', texture_scale=(10, 10))


chassis = Entity(parent=rover, model='cube', scale=(2, 0.4, 3), color=color.gray)

wheel_radius = 0.4
wheel_specs = [
    ("front_right", ( 1.15, -0.1,  1.0)),
    ("front_left",  (-1.15, -0.1,  1.0)),
    ("back_left",   (-1.15, -0.1, -1.0)),
    ("back_right",  ( 1.15, -0.1, -1.0)),
]

pivots = {}
wheels = []

for name, pos in wheel_specs:
    pivot = Entity(parent=rover, position=pos)
    pivots[name] = pivot

    w = Entity(
        parent=pivot,
        model=Cylinder(resolution=24, radius=wheel_radius, height=0.2),
        position=(0, 0, 0),
        color=color.azure,
        rotation_z=90
    )
    Entity(parent=w, model='cube', scale=(0.5, 0.22, 0.08), color=color.orange)
    wheels.append(w)


shoulder = Entity(parent=rover, position=(0, 0.2, -0.5))
upper_arm = Entity(parent=shoulder, model='cube', scale=(0.3, 3.0, 0.3), position=(0, 1.5, 0), color=color.orange)


elbow = Entity(parent=shoulder, position=(0, 3.0, 0))
Entity(parent=elbow, model='sphere', scale=0.45, color=color.gray) 
forearm = Entity(parent=elbow, model='cube', scale=(0.25, 2.0, 0.25), position=(0, 1.0, 0), color=color.azure)


wrist = Entity(parent=elbow, position=(0, 2.0, 0))
Entity(parent=wrist, model='sphere', scale=0.42, color=color.gray)  


left_claw_pivot = Entity(parent=wrist, position=(-0.1, 0.18, 0))
right_claw_pivot = Entity(parent=wrist, position=( 0.1, 0.18, 0))

def build_crab_pincer(pivot, side):
   
    pincer_arm = Entity(
        parent=pivot,
        model='cube',
        scale=(0.12, 0.65, 0.16),
        position=(side * 0.08, 0.30, 0),
        rotation_z=-side * 18,
        color=color.pink
    )
    
    claw_tip = Entity(
        parent=pincer_arm,
        model='cube',
        scale=(0.10, 0.45, 0.14),
        position=(side * 0.14, 0.42, 0),
        rotation_z=-side * 55,
        color=color.cyan
    )
    return pivot, pincer_arm, claw_tip

build_crab_pincer(left_claw_pivot, side=-0.5)
build_crab_pincer(right_claw_pivot, side=0.5)


target_cube = Entity(model='cube', scale=0.45, position=(0, 0.225, 2.4), color=color.gold, collider='box')


head_stand_pivot = Entity(parent=rover, position=(0, 0.2, 1.1))
Entity(parent=head_stand_pivot, model='cube', scale=(0.2, 0.9, 0.2), position=(0, 0.45, 0), color=color.black)

head_pivot = Entity(parent=head_stand_pivot, position=(0, 0.9, 0))
Entity(parent=head_pivot, model='cube', scale=(1.5, 0.7, 0.45), position=(0, 0.35, 0), color=color.pink)

eye_positions = [(0.45, 0.35, 0.24), (-0.45, 0.35, 0.24)]
eyes = []
for pos in eye_positions:
    eye = Entity(
        parent=head_pivot,
        model=Cylinder(resolution=24, radius=0.22, height=0.08),
        position=pos,
        rotation_x=90,
        color=color.black
    )
    eyes.append(eye)

claw_closed_amount = 0.0  

def update():
    global claw_closed_amount

  
    speed = 0
    if held_keys['w']:
        speed = 4
    if held_keys['s']:
        speed = -4

    rover.position += rover.forward * speed * time.dt

    if held_keys['a']:
        rover.rotation_y -= 75 * time.dt
    if held_keys['d']:
        rover.rotation_y += 75 * time.dt

   
    spin_delta = (speed / wheel_radius) * 57.3 * time.dt
    for w in wheels:
        w.rotation_x += spin_delta

   
    if held_keys['left arrow']:
        shoulder.rotation_y -= 60 * time.dt
    if held_keys['right arrow']:
        shoulder.rotation_y += 60 * time.dt

    if held_keys['up arrow']:
        shoulder.rotation_x += 60 * time.dt
    if held_keys['down arrow']:
        shoulder.rotation_x -= 60 * time.dt

    
    if held_keys['0']:
        elbow.rotation_x += 60 * time.dt
    if held_keys['1']:
        elbow.rotation_x -= 60 * time.dt

   
    if held_keys['2']:
        head_stand_pivot.rotation_y -= 60 * time.dt
    if held_keys['3']:
        head_stand_pivot.rotation_y += 60 * time.dt

  
    target_close = claw_closed_amount
    if held_keys['c']:
        target_close = 1.0
    elif held_keys['o']:
        target_close = 0.0

    claw_closed_amount = lerp(claw_closed_amount, target_close, time.dt * 8)

    
    left_claw_pivot.rotation_z = lerp(-15, 32, claw_closed_amount)
    right_claw_pivot.rotation_z = lerp( 15,-32, claw_closed_amount)

app.run()