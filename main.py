import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math


# ============================================================
# 3D TRANSFORMATION PROJECT
# Demonstrates:
# Translation
# Rotation
# Scaling
# Reflection
# Shearing
# Combined Transformations
# ============================================================


WIDTH = 1000
HEIGHT = 700


# ------------------------------------------------------------
# Transformation variables
# ------------------------------------------------------------

translation = [0.0, 0.0, -6.0]

rotation = [0.0, 0.0, 0.0]

scale = [1.0, 1.0, 1.0]

# Reflection factors
reflection = [1.0, 1.0, 1.0]

# Shearing factors
shear_xy = 0.0
shear_xz = 0.0
shear_yx = 0.0
shear_yz = 0.0
shear_zx = 0.0
shear_zy = 0.0


# ------------------------------------------------------------
# Cube vertices
# ------------------------------------------------------------

vertices = (
    (-1, -1, -1),
    ( 1, -1, -1),
    ( 1,  1, -1),
    (-1,  1, -1),

    (-1, -1,  1),
    ( 1, -1,  1),
    ( 1,  1,  1),
    (-1,  1,  1),
)


# ------------------------------------------------------------
# Cube faces
# ------------------------------------------------------------

faces = (
    (0, 1, 2, 3),  # Back
    (4, 5, 6, 7),  # Front
    (0, 4, 7, 3),  # Left
    (1, 5, 6, 2),  # Right
    (3, 2, 6, 7),  # Top
    (0, 1, 5, 4),  # Bottom
)


# ------------------------------------------------------------
# Different face colors
# ------------------------------------------------------------

colors = (
    (1.0, 0.0, 0.0),  # Red
    (0.0, 1.0, 0.0),  # Green
    (0.0, 0.0, 1.0),  # Blue
    (1.0, 1.0, 0.0),  # Yellow
    (1.0, 0.0, 1.0),  # Magenta
    (0.0, 1.0, 1.0),  # Cyan
)


# ------------------------------------------------------------
# Draw cube
# ------------------------------------------------------------

def draw_cube():

    glBegin(GL_QUADS)

    for i, face in enumerate(faces):

        glColor3fv(colors[i])

        for vertex in face:
            glVertex3fv(vertices[vertex])

    glEnd()


# ------------------------------------------------------------
# Draw coordinate axes
# ------------------------------------------------------------

def draw_axes():

    glLineWidth(3)

    glBegin(GL_LINES)

    # X axis - Red
    glColor3f(1, 0, 0)
    glVertex3f(-5, 0, 0)
    glVertex3f(5, 0, 0)

    # Y axis - Green
    glColor3f(0, 1, 0)
    glVertex3f(0, -5, 0)
    glVertex3f(0, 5, 0)

    # Z axis - Blue
    glColor3f(0, 0, 1)
    glVertex3f(0, 0, -5)
    glVertex3f(0, 0, 5)

    glEnd()


# ------------------------------------------------------------
# Apply shear transformation
# ------------------------------------------------------------

def apply_shear():

    matrix = [
        1.0,       shear_yx, shear_zx, 0.0,
        shear_xy,  1.0,      shear_zy, 0.0,
        shear_xz,  shear_yz, 1.0,      0.0,
        0.0,       0.0,      0.0,      1.0
    ]

    glMultMatrixf(matrix)


# ------------------------------------------------------------
# Apply all transformations
# ------------------------------------------------------------

def apply_transformations():

    # 1. Translation
    glTranslatef(
        translation[0],
        translation[1],
        translation[2]
    )

    # 2. Rotation around X
    glRotatef(rotation[0], 1, 0, 0)

    # 3. Rotation around Y
    glRotatef(rotation[1], 0, 1, 0)

    # 4. Rotation around Z
    glRotatef(rotation[2], 0, 0, 1)

    # 5. Scaling
    glScalef(
        scale[0] * reflection[0],
        scale[1] * reflection[1],
        scale[2] * reflection[2]
    )

    # 6. Shearing
    apply_shear()


# ------------------------------------------------------------
# Reset everything
# ------------------------------------------------------------

def reset_transformations():

    translation[:] = [0.0, 0.0, -6.0]

    rotation[:] = [0.0, 0.0, 0.0]

    scale[:] = [1.0, 1.0, 1.0]

    reflection[:] = [1.0, 1.0, 1.0]

    global shear_xy
    global shear_xz
    global shear_yx
    global shear_yz
    global shear_zx
    global shear_zy

    shear_xy = 0.0
    shear_xz = 0.0
    shear_yx = 0.0
    shear_yz = 0.0
    shear_zx = 0.0
    shear_zy = 0.0


# ------------------------------------------------------------
# Display instructions in terminal
# ------------------------------------------------------------

def print_controls():

    print()
    print("=" * 65)
    print("             3D OPENGL TRANSFORMATION PROJECT")
    print("=" * 65)

    print()
    print("TRANSLATION")
    print("  W / S       Move Up / Down")
    print("  A / D       Move Left / Right")
    print("  Q / E       Move Forward / Backward")

    print()
    print("ROTATION")
    print("  Arrow Up    Rotate X positive")
    print("  Arrow Down  Rotate X negative")
    print("  Arrow Left  Rotate Y negative")
    print("  Arrow Right Rotate Y positive")
    print("  Z / X       Rotate Z")

    print()
    print("SCALING")
    print("  +           Increase size")
    print("  -           Decrease size")

    print()
    print("REFLECTION")
    print("  1           Reflect X")
    print("  2           Reflect Y")
    print("  3           Reflect Z")

    print()
    print("SHEARING")
    print("  I / K       Shear X-Y")
    print("  J / L       Shear Y-X")
    print("  U / O       Shear X-Z")

    print()
    print("OTHER")
    print("  R           Reset transformations")
    print("  ESC         Exit")

    print()
    print("=" * 65)
    print()


# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------

def main():

    global shear_xy
    global shear_xz
    global shear_yx

    pygame.init()

    pygame.display.set_caption(
        "3D OpenGL Transformation Project"
    )

    pygame.display.set_mode(
        (WIDTH, HEIGHT),
        DOUBLEBUF | OPENGL
    )

    # --------------------------------------------------------
    # OpenGL setup
    # --------------------------------------------------------

    glEnable(GL_DEPTH_TEST)

    glDepthFunc(GL_LESS)

    glClearColor(
        0.05,
        0.05,
        0.08,
        1.0
    )

    # --------------------------------------------------------
    # Perspective projection
    # --------------------------------------------------------

    glMatrixMode(GL_PROJECTION)

    glLoadIdentity()

    gluPerspective(
        45,
        WIDTH / HEIGHT,
        0.1,
        100.0
    )

    glMatrixMode(GL_MODELVIEW)

    print_controls()

    clock = pygame.time.Clock()

    running = True

    while running:

        # ----------------------------------------------------
        # Event handling
        # ----------------------------------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                # Exit
                if event.key == K_ESCAPE:
                    running = False

                # Reset
                elif event.key == K_r:
                    reset_transformations()

                # Reflection X
                elif event.key == K_1:
                    reflection[0] *= -1

                # Reflection Y
                elif event.key == K_2:
                    reflection[1] *= -1

                # Reflection Z
                elif event.key == K_3:
                    reflection[2] *= -1

        # ----------------------------------------------------
        # Continuous keyboard controls
        # ----------------------------------------------------

        keys = pygame.key.get_pressed()

        speed = 0.08
        rotation_speed = 2.0
        scale_speed = 0.02
        shear_speed = 0.02

        # ----------------------------------------------------
        # Translation
        # ----------------------------------------------------

        if keys[K_w]:
            translation[1] += speed

        if keys[K_s]:
            translation[1] -= speed

        if keys[K_a]:
            translation[0] -= speed

        if keys[K_d]:
            translation[0] += speed

        if keys[K_q]:
            translation[2] += speed

        if keys[K_e]:
            translation[2] -= speed

        # ----------------------------------------------------
        # Rotation X
        # ----------------------------------------------------

        if keys[K_UP]:
            rotation[0] += rotation_speed

        if keys[K_DOWN]:
            rotation[0] -= rotation_speed

        # ----------------------------------------------------
        # Rotation Y
        # ----------------------------------------------------

        if keys[K_LEFT]:
            rotation[1] -= rotation_speed

        if keys[K_RIGHT]:
            rotation[1] += rotation_speed

        # ----------------------------------------------------
        # Rotation Z
        # ----------------------------------------------------

        if keys[K_z]:
            rotation[2] += rotation_speed

        if keys[K_x]:
            rotation[2] -= rotation_speed

        # ----------------------------------------------------
        # Scaling
        # ----------------------------------------------------

        if keys[K_EQUALS] or keys[K_KP_PLUS]:
            scale[0] += scale_speed
            scale[1] += scale_speed
            scale[2] += scale_speed

        if keys[K_MINUS] or keys[K_KP_MINUS]:

            scale[0] = max(0.1, scale[0] - scale_speed)
            scale[1] = max(0.1, scale[1] - scale_speed)
            scale[2] = max(0.1, scale[2] - scale_speed)

        # ----------------------------------------------------
        # Shearing
        # ----------------------------------------------------

        if keys[K_i]:
            shear_xy += shear_speed

        if keys[K_k]:
            shear_xy -= shear_speed

        if keys[K_j]:
            shear_yx += shear_speed

        if keys[K_l]:
            shear_yx -= shear_speed

        if keys[K_u]:
            shear_xz += shear_speed

        if keys[K_o]:
            shear_xz -= shear_speed

        # ----------------------------------------------------
        # Clear screen
        # ----------------------------------------------------

        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )

        glLoadIdentity()

        # ----------------------------------------------------
        # Draw coordinate system
        # ----------------------------------------------------

        draw_axes()

        # ----------------------------------------------------
        # Apply transformations
        # ----------------------------------------------------

        glPushMatrix()

        apply_transformations()

        # ----------------------------------------------------
        # Draw transformed cube
        # ----------------------------------------------------

        draw_cube()

        glPopMatrix()

        # ----------------------------------------------------
        # Update display
        # ----------------------------------------------------

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


# ------------------------------------------------------------
# Start program
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
