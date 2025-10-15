import glfw
from OpenGL.GL import *

vert = [
    [-1.0,0.0],
    [0.0,-1.0],
    [1.0,0.0],
    [0.0,0.0],
    [0.5,1.0],
    [1.0,0.0]
]

cores = [
    [1,0,0],
    [0,0,0],
    [1,0,0],
    [0,0,1],
    [1,1,1],
    [0,0,1],
]

def init():
    glClearColor(0.5,0.5,0.5,1)

def render():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1,0,0)
    glBegin(GL_TRIANGLES)
    for v,c in zip(vert,cores):
        glColor3fv(c)
        glVertex2fv(v)
    glEnd()

def main():
    glfw.init()
    window = glfw.create_window(500,500,'figura 2', None, None)
    glfw.make_context_current(window)
    init()

    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        glfw.swap_buffers(window)
    glfw.terminate()

if __name__ == '__main__':
    main()