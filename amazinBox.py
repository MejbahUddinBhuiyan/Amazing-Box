from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# ------------------ GLOBALS ------------------
WIDTH, HEIGHT = 1000, 500
speed = 0.5
size = 5
moveList = [(-1, 1), (-1, -1), (1, -1), (1, 1)]
pointList = []

blinkingFlag = False
blinkingTime = 0
freze = False

colors = [
    (1.0, 0.0, 0.0),
    (0.0, 1.0, 0.0),
    (0.0, 0.0, 1.0),
    (1.0, 1.0, 0.0),
    (1.0, 1.0, 1.0),
    (0.5, 0.0, 0.5)
]

# ------------------ POINT CLASS ------------------
class NewPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = size
        self.speed = speed
        self.colorRGB = random.choice(colors)
        self.R, self.G, self.B = self.colorRGB
        self.dx, self.dy = random.choice(moveList)

    def move(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed

        if self.x <= 0 or self.x >= WIDTH:
            self.dx *= -1
        if self.y <= 0 or self.y >= HEIGHT:
            self.dy *= -1

    def draw(self):
        glColor3f(self.R, self.G, self.B)
        glVertex2f(self.x, self.y)

# ------------------ BLINKING ------------------
def startBlinking():
    global blinkingTime
    blinkingTime += 1

    if blinkingTime % 25 != 0:
        return

    for p in pointList:
        if (p.R, p.G, p.B) == (0, 0, 0):
            p.R, p.G, p.B = p.colorRGB
        else:
            p.R, p.G, p.B = 0, 0, 0

def stopBlinking():
    global blinkingTime
    blinkingTime = 0
    for p in pointList:
        p.R, p.G, p.B = p.colorRGB

# ------------------ INPUT HANDLERS ------------------
def mouse_listener(button, state, x, y):
    global blinkingFlag
    if state != GLUT_DOWN:
        return

    if button == GLUT_RIGHT_BUTTON:
        pointList.append(NewPoint(x, HEIGHT - y))

    elif button == GLUT_LEFT_BUTTON:
        blinkingFlag = not blinkingFlag
        if not blinkingFlag:
            stopBlinking()

def keyboard_listener(key, x, y):
    global freze
    if key == b' ':
        freze = not freze

def special_key_listener(key, x, y):
    global speed
    if key == GLUT_KEY_UP:
        speed *= 2
    elif key == GLUT_KEY_DOWN:
        speed /= 2

    for p in pointList:
        p.speed = speed

# ------------------ RENDERING ------------------
def setup_projection():
    glViewport(0, 0, WIDTH, HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, 0, 1)
    glMatrixMode(GL_MODELVIEW)

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()
    setup_projection()

    glPointSize(size)
    glBegin(GL_POINTS)
    for p in pointList:
        p.draw()
    glEnd()

    glutSwapBuffers()

# ------------------ ANIMATION LOOP ------------------
def timer(value):
    if not freze:
        for p in pointList:
            p.move()
        if blinkingFlag:
            startBlinking()

    glutPostRedisplay()
    glutTimerFunc(16, timer, 0)  # ~60 FPS

# ------------------ MAIN ------------------
def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
    glutInitWindowSize(WIDTH, HEIGHT)
    glutInitWindowPosition(450, 250)
    glutCreateWindow(b"Amazing Box")

    glutDisplayFunc(display)
    glutMouseFunc(mouse_listener)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutTimerFunc(0, timer, 0)

    glClearColor(0, 0, 0, 1)
    glutMainLoop()

if __name__ == "__main__":
    main()
