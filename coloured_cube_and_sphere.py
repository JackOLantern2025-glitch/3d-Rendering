#added colouring and a sphere which is hard to tell for now that its 3d (will fix with lighting later)
import math
import tkinter as tk
import time

root = tk.Tk()

class Camera():
    def __init__(self, id, x, y, z, theta, psi, fov):
        self.type = "camera"
        self.id = id
        self.x = x
        self.y = y
        self.z = z
        self.theta = theta
        self.psi = psi
        self.fov = fov

    def render_spin(self, resolution, frames):
        canvas = tk.Canvas(root, width=resolution, height=9/16*resolution)
        canvas.pack()
        env = Environment()
        cube = Cube(0, 0, 0, 0, 1, "blue")
        env.add_entity(cube)
        env.add_entity(self)
        while True:
            for i in range(0,frames):
                self.x = 3*math.cos(2*math.pi*i/frames)
                self.y = 3*math.sin(2*math.pi*i/frames)
                self.theta = 360*i/frames + 180
                self.renderpic(resolution, env, canvas)
                root.update()
                canvas.delete("all")


    def renderpic(self, resolution, env, canvas):
        entities = env.piclist()
        for entity in entities:
            if entity[0] == "cube":
                for triangle in entity[1]:
                    trianglepos = []
                    i=0
                    for point in triangle:
                        dx = point[0] - self.x
                        dy = point[1] - self.y
                        dz = point[2] - self.z
                        angle1 = math.degrees(math.atan2(dy,dx))
                        rel_angle1 = angle1-self.theta
                        forward_distance = math.sqrt(dx**2+dy**2) * math.cos(math.radians(rel_angle1))
                        angle2 = math.degrees(math.atan2(dz,forward_distance))
                        screenposx = math.sqrt(2) * math.tan(math.radians(angle1-self.theta)) / math.sqrt(1-math.cos(math.radians(self.fov))) * resolution / 2
                        screenposy = math.sqrt(2) * math.tan(math.radians(angle2-self.psi)) / math.sqrt(1-math.cos(math.radians(self.fov))) * resolution / 2
                        if (abs((angle1 - self.theta + 180)%360-180) < self.fov / 2 and abs((angle2 - self.psi + 180)%360-180) < 9 / 32 * self.fov):
                            i+=1
                        trianglepos.append([-screenposx+resolution/2,-screenposy+resolution*9/32])
                    if i > 0:
                        n=0
                        """for point in trianglepos:
                            n+=1
                            if len(trianglepos) > n:
                                canvas.create_line(point[0],point[1],trianglepos[n][0],trianglepos[n][1])
                            else:
                                canvas.create_line(point[0],point[1],trianglepos[0][0],trianglepos[0][1])"""
                        canvas.create_polygon(trianglepos,fill=entity[2], outline="")
            elif entity[0] == "sphere":
                dx = entity[1][0][0] - self.x
                dy = entity[1][0][1] - self.y
                dz = entity[1][0][2] - self.z
                radius = entity[1][1]
                distance = math.sqrt(dx**2 + dy**2 + dz**2)
                screenradius = radius / distance * resolution
                angle1 = math.degrees(math.atan2(dy,dx))
                rel_angle1 = angle1-self.theta
                forward_distance = math.sqrt(dx**2+dy**2) * math.cos(math.radians(rel_angle1))
                angle2 = math.degrees(math.atan2(dz,forward_distance))
                screenposx = math.sqrt(2) * math.tan(math.radians(angle1-self.theta)) / math.sqrt(1-math.cos(math.radians(self.fov))) * resolution / 2
                screenposy = math.sqrt(2) * math.tan(math.radians(angle2-self.psi)) / math.sqrt(1-math.cos(math.radians(self.fov))) * resolution / 2
                if (abs((angle1 - self.theta + 180)%360-180) < self.fov / 2 and abs((angle2 - self.psi + 180)%360-180) < 9 / 32 * self.fov):
                    canvas.create_oval(-screenposx - screenradius + resolution/2,-screenposy - screenradius + resolution*9/32,-screenposx + screenradius + resolution/2,-screenposy + screenradius + resolution*9/32, fill=entity[2], outline="")

     
class Cube():
    def __init__(self, id, x, y, z, l, colour):
        self.type = "cube"
        self.id = id
        self.colour = colour
        self.x = x
        self.y = y
        self.z = z
        self.l = l
        self.points = [[x+l/2, y+l/2, z+l/2], [x+l/2, y+l/2, z-l/2], [x+l/2, y-l/2, z+l/2], [x+l/2, y-l/2, z-l/2], [x-l/2, y+l/2, z+l/2], [x-l/2, y+l/2, z-l/2], [x-l/2, y-l/2, z+l/2], [x-l/2, y-l/2, z-l/2]]
        self.triangles = [
    [0, 1, 3],
    [0, 3, 2],

    [4, 6, 7],
    [4, 7, 5],

    [0, 4, 5],
    [0, 5, 1],

    [2, 3, 7],
    [2, 7, 6],

    [0, 2, 6],
    [0, 6, 4],

    [1, 5, 7],
    [1, 7, 3]
]

class Sphere():
    def __init__(self, id, x, y, z, r, colour):
        self.type = "sphere"
        self.id = id
        self.x = x
        self.y = y
        self.z = z
        self.radius = r
        self.colour = colour

class Environment():
    def __init__(self):
        self.entities = []

    def add_entity(self, entity):
        self.entities.append(entity)

    def piclist(self):
        fulldata = []
        for entity in self.entities:
            entitydata = []
            i=0
            n=0
            if not entity.type == "camera":
                if entity.type == "cube":
                    for triangle in entity.triangles:
                        i+=1
                        triangle_data = []
                        for point in triangle:
                            n+=1
                            triangle_data.append(entity.points[point])
                        entitydata.append(triangle_data)
                if entity.type == "sphere":
                    entitydata.append([entity.x,entity.y,entity.z])
                    entitydata.append(entity.radius)
                fulldata.append([entity.type,entitydata,entity.colour])
        return fulldata
resolution = 400
frames = 2000
camera = Camera(1,-5,0,0,0,0,120)
canvas = tk.Canvas(root, width=resolution, height=9/16*resolution)
canvas.pack()
env = Environment()
sphere = Sphere(0, 0, 0, 0, 1, "blue")
env.add_entity(sphere)
env.add_entity(camera)
camera.renderpic(resolution, env, canvas)
root.update_idletasks()
root.update()
root.mainloop()
