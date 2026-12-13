from ursina import *

app = Ursina()
EditorCamera()  

rover = Entity(position=(0, 0.5, 0))


Entity(model='plane', scale=50, color=color.dark_gray, texture='white_cube', texture_scale=(10, 10))


base = Entity(parent=rover, model='cube', scale=(2, 0.4, 3), color=color.gray)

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
upper_arm = Entity(parent=shoulder, model='cube', scale=(0.3, 4, 0.3), position=(0, 2, 0), color=color.orange)

lower_joint = Entity(parent=shoulder, position=(0,3,0))
ljoint= Entity(parent=lower_joint, model= 'sphere', scale=0.5,position=(0, 1, 0), color=color.gray)

elbow = Entity(parent=lower_joint, position=(0, 1, 0))
forearm = Entity(parent=elbow, model='cube', scale=(0.25, 2, 0.25), position=(0, 1, 0), color=color.azure)

head_stand_pivot = Entity(parent=rover,position=(0, 0.5, 1.3))
head_stand = Entity(model="cube", parent=head_stand_pivot, scale=(0.2,1,0.2), position=(0,0,0), color=color.black)

head_pivot = Entity(parent=head_stand_pivot, position=(0,0.5,0))
head = Entity(model='cube', scale=(1.7,0.8,0.5),parent=head_pivot, position=(0, 0,0), color=color.pink)

eye_position = [(0.5,0,0.25),(-0.5,0,0.25)]
eyes = []
for pos in eye_position:
    eye_position=Entity(parent=head_pivot,model=Cylinder(resolution=24, radius=0.5, height=0.1), 
                        scale=(0.5),position=pos,color=color.black,rotation_x=90)
    eyes.append(eye_position)
     

upper_joint = Entity(parent=elbow, position=(0,1,0))
ujoint= Entity(parent=upper_joint, model= 'sphere', scale=0.5,position=(0, 1, 0), color=color.gray) 

tip_base = [(0.2,1.5,0),(-0.2,1.5,0)]
base=[]

for pos in tip_base:
     tip_base= Entity(parent=upper_joint,
                      model="cube",
                      scale=(0.1,1,0.1),
                      color=color.pink,
                      position=pos)
     base.append(tip_base)
     Entity(parent=tip_base,
                      model=Cylinder(resolution=24, radius=0.5, height=0.1),
                      color=color.gray,
                      position=(0,0.5,0))
     base.append(tip_base)
     


def update():
   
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
    

app.run()