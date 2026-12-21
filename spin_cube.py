#spinning cube version. I am going to work on changing from turtle to pygame or something next
import math
import turtle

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
        env = Environment()
        cube = Cube(0, 0, 0, 0, 1)
        env.add_entity(cube)
        env.add_entity(self)
        while True:
            for i in range(0,frames):
                self.x = 3*math.cos(2*math.pi*i/frames)
                self.y = 3*math.sin(2*math.pi*i/frames)
                print(i)
                self.theta = 360*i/frames + 180
                print(self.theta)
                self.renderpic(resolution, env)
                t.clear()

    def renderpic(self, resolution, env):
        entities = env.piclist()
        positions = []
        for entity in entities:
            for triangle in entity:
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
                    trianglepos.append([screenposx,screenposy])
                if i > 0:
                    positions.append(trianglepos)
        #print(positions)
        n=0
        for triangle in positions:
            i=0
            for point in triangle:
                i+=1
                t.penup()
                t.goto(point[0],point[1])
                t.pendown()
                if len(triangle) > i:
                    t.goto(triangle[i][0], triangle[i][1])
                else:
                    t.goto(triangle[0][0], triangle[0][1])

        
class Cube():
    def __init__(self, id, x, y, z, l):
        self.type = "cube"
        self.id = id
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


class Environment():
    def __init__(self):
        self.entities = []

    def add_entity(self, entity):
        self.entities.append(entity)

    def piclist(self):
        fulldata = []
        for entity in self.entities:
            entitydata = []
            if not entity.type == "camera":
                if entity.type == "cube":
                    for triangle in entity.triangles:
                        triangle_data = []
                        for point in triangle:
                            triangle_data.append(entity.points[point])
                        entitydata.append(triangle_data)
                fulldata.append(entitydata)
        return fulldata


t=turtle.Turtle()
t.speed(0)
camera = Camera(1,3,0,0,0,0,120)
camera.render_spin(600, 30)
