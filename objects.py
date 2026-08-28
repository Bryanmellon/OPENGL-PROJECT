from OpenGL.GL import glBegin, glColor3fv, glVertex3fv, glEnd, GL_QUADS, glNormal3fv, GL_TRIANGLES, glGenBuffers, glBindBuffer, glBufferData, GL_ARRAY_BUFFER, GL_STATIC_DRAW, glEnableVertexAttribArray, glVertexAttribPointer, GL_FLOAT, GL_FALSE, glDrawArrays, glGenVertexArrays, glBindVertexArray
import numpy as np
import ctypes

# --- Cube (main body) ---

cube_vertices = np.array([
    # positions      # normals
    -1.0, -1.0, -1.0,  0.0,  0.0, -1.0,
     1.0, -1.0, -1.0,  0.0,  0.0, -1.0,
     1.0,  1.0, -1.0,  0.0,  0.0, -1.0,
     1.0,  1.0, -1.0,  0.0,  0.0, -1.0,
    -1.0,  1.0, -1.0,  0.0,  0.0, -1.0,
    -1.0, -1.0, -1.0,  0.0,  0.0, -1.0,

    -1.0, -1.0,  1.0,  0.0,  0.0,  1.0,
     1.0, -1.0,  1.0,  0.0,  0.0,  1.0,
     1.0,  1.0,  1.0,  0.0,  0.0,  1.0,
     1.0,  1.0,  1.0,  0.0,  0.0,  1.0,
    -1.0,  1.0,  1.0,  0.0,  0.0,  1.0,
    -1.0, -1.0,  1.0,  0.0,  0.0,  1.0,

    -1.0,  1.0,  1.0, -1.0,  0.0,  0.0,
    -1.0,  1.0, -1.0, -1.0,  0.0,  0.0,
    -1.0, -1.0, -1.0, -1.0,  0.0,  0.0,
    -1.0, -1.0, -1.0, -1.0,  0.0,  0.0,
    -1.0, -1.0,  1.0, -1.0,  0.0,  0.0,
    -1.0,  1.0,  1.0, -1.0,  0.0,  0.0,

     1.0,  1.0,  1.0,  1.0,  0.0,  0.0,
     1.0,  1.0, -1.0,  1.0,  0.0,  0.0,
     1.0, -1.0, -1.0,  1.0,  0.0,  0.0,
     1.0, -1.0, -1.0,  1.0,  0.0,  0.0,
     1.0, -1.0,  1.0,  1.0,  0.0,  0.0,
     1.0,  1.0,  1.0,  1.0,  0.0,  0.0,

    -1.0, -1.0, -1.0,  0.0, -1.0,  0.0,
     1.0, -1.0, -1.0,  0.0, -1.0,  0.0,
     1.0, -1.0,  1.0,  0.0, -1.0,  0.0,
     1.0, -1.0,  1.0,  0.0, -1.0,  0.0,
    -1.0, -1.0,  1.0,  0.0, -1.0,  0.0,
    -1.0, -1.0, -1.0,  0.0, -1.0,  0.0,

    -1.0,  1.0, -1.0,  0.0,  1.0,  0.0,
     1.0,  1.0, -1.0,  0.0,  1.0,  0.0,
     1.0,  1.0,  1.0,  0.0,  1.0,  0.0,
     1.0,  1.0,  1.0,  0.0,  1.0,  0.0,
    -1.0,  1.0,  1.0,  0.0,  1.0,  0.0,
    -1.0,  1.0, -1.0,  0.0,  1.0,  0.0
], dtype=np.float32)

# --- Pyramid (roof) ---
pyramid_vertices = np.array([
    # positions      # normals
    -1.5, 1.0, -1.5,  0.0, 0.5, -1.0, # Back
     1.5, 1.0, -1.5,  0.0, 0.5, -1.0,
     0.0, 2.5,  0.0,  0.0, 0.5, -1.0,

     1.5, 1.0, -1.5,  1.0, 0.5,  0.0, # Right
     1.5, 1.0,  1.5,  1.0, 0.5,  0.0,
     0.0, 2.5,  0.0,  1.0, 0.5,  0.0,

     1.5, 1.0,  1.5,  0.0, 0.5,  1.0, # Front
    -1.5, 1.0,  1.5,  0.0, 0.5,  1.0,
     0.0, 2.5,  0.0,  0.0, 0.5,  1.0,

    -1.5, 1.0,  1.5, -1.0, 0.5,  0.0, # Left
    -1.5, 1.0, -1.5, -1.0, 0.5,  0.0,
     0.0, 2.5,  0.0, -1.0, 0.5,  0.0,
], dtype=np.float32)

def setup_object(vertices):
    """Sets up the VBO and VAO for an object."""
    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)
    # Position attribute
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 6 * vertices.itemsize, None)
    glEnableVertexAttribArray(0)
    # Normal attribute
    glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 6 * vertices.itemsize, ctypes.c_void_p(3 * vertices.itemsize))
    glEnableVertexAttribArray(1)
    glBindVertexArray(0)

    return vao


cube_vao = None
pyramid_vao = None

def init_objects():
    """Initializes the VBOs and VAOs for all objects."""
    global cube_vao, pyramid_vao
    cube_vao = setup_object(cube_vertices)
    pyramid_vao = setup_object(pyramid_vertices)

def draw_composite_object():
    """Draws a composite object made of a cube and a pyramid."""
    if cube_vao is None or pyramid_vao is None:
        print("Warning: Object VAOs not initialized. Call init_objects() first.")
        return

    glBindVertexArray(cube_vao)
    glDrawArrays(GL_TRIANGLES, 0, 36)

    glBindVertexArray(pyramid_vao)
    glDrawArrays(GL_TRIANGLES, 0, 12)

    glBindVertexArray(0)