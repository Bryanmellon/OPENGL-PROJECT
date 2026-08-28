# Import necessary libraries
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math


# ============================================================
# 3D TRANSFORMATION PROJECT
# This project demonstrates various 3D transformations on a cube.
# You can perform the following transformations:
# - Translation: Move the cube in 3D space.
# - Rotation: Rotate the cube around its axes.
# - Scaling: Change the size of the cube.
# - Reflection: Flip the cube across its axes.
# - Shearing: Skew the cube.
# - Combined Transformations: Apply multiple transformations at once.
# ============================================================


# Set the dimensions of the display window
WIDTH = 1000
HEIGHT = 700


# ------------------------------------------------------------
# Transformation variables
# These variables store the current state of the transformations.
# ------------------------------------------------------------

# Translation values for X, Y, and Z axes
translation = [0.0, 0.0, -6.0]

# Rotation values for X, Y, and Z axes
rotation = [0.0, 0.0, 0.0]

# Scaling values for X, Y, and Z axes
scale = [1.0, 1.0, 1.0]

# Reflection factors for X, Y, and Z axes (1.0 for normal, -1.0 for reflected)
reflection = [1.0, 1.0, 1.0]

# Shearing factors for different axis combinations
shear_xy = 0.0
shear_xz = 0.0
shear_yx = 0.0
shear_yz = 0.0
shear_zx = 0.0
shear_zy = 0.0


# ------------------------------------------------------------
# Cube vertices
# The 8 vertices of the cube are defined here.
# Each vertex is a tuple of (x, y, z) coordinates.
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
# The 6 faces of the cube are defined here.
# Each face is a tuple of 4 vertex indices.
# ------------------------------------------------------------

faces = (
    (0, 1, 2, 3),  # Back face
    (4, 5, 6, 7),  # Front face
    (0, 4, 7, 3),  # Left face
    (1, 5, 6, 2),  # Right face
    (3, 2, 6, 7),  # Top face
    (0, 1, 5, 4),  # Bottom face
)


# ------------------------------------------------------------
# Different face colors
# Each face of the cube will have a different color.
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
# This function draws the cube using the defined vertices and faces.
# ------------------------------------------------------------

def draw_cube():

    # Start drawing quads (four-sided polygons)
    glBegin(GL_QUADS)

    # Iterate through each face of the cube
    for i, face in enumerate(faces):

        # Set the color for the current face
        glColor3fv(colors[i])

        # Draw the vertices of the face
        for vertex in face:
            glVertex3fv(vertices[vertex])

    # End drawing
    glEnd()


# ------------------------------------------------------------
# Draw coordinate axes
# This function draws the X, Y, and Z axes for reference.
# ------------------------------------------------------------

def draw_axes():

    # Set the line width for the axes
    glLineWidth(3)

    # Start drawing lines
    glBegin(GL_LINES)

    # X axis in Red
    glColor3f(1, 0, 0)
    glVertex3f(-5, 0, 0)
    glVertex3f(5, 0, 0)

    # Y axis in Green
    glColor3f(0, 1, 0)
    glVertex3f(0, -5, 0)
    glVertex3f(0, 5, 0)

    # Z axis in Blue
    glColor3f(0, 0, 1)
    glVertex3f(0, 0, -5)
    glVertex3f(0, 0, 5)

    # End drawing
    glEnd()


# ------------------------------------------------------------
# Apply shear transformation
# This function applies a shear transformation to the cube.
# ------------------------------------------------------------

def apply_shear():

    # Create a shear matrix
    matrix = [
        1.0,       shear_yx, shear_zx, 0.0,
        shear_xy,  1.0,      shear_zy, 0.0,
        shear_xz,  shear_yz, 1.0,      0.0,
        0.0,       0.0,      0.0,      1.0
    ]

    # Multiply the current matrix by the shear matrix
    glMultMatrixf(matrix)


# ------------------------------------------------------------
# Apply all transformations
# This function applies all the transformations in a specific order.
# ------------------------------------------------------------

def apply_transformations():

    # 1. Apply translation
    glTranslatef(
        translation[0],
        translation[1],
        translation[2]
    )

    # 2. Apply rotation around the X axis
    glRotatef(rotation[0], 1, 0, 0)

    # 3. Apply rotation around the Y axis
    glRotatef(rotation[1], 0, 1, 0)

    # 4. Apply rotation around the Z axis
    glRotatef(rotation[2], 0, 0, 1)

    # 5. Apply scaling and reflection
    glScalef(
        scale[0] * reflection[0],
        scale[1] * reflection[1],
        scale[2] * reflection[2]
    )

    # 6. Apply shearing
    apply_shear()


# ------------------------------------------------------------
# Reset everything
# This function resets all transformations to their initial values.
# ------------------------------------------------------------

def reset_transformations():

    # Reset translation
    translation[:] = [0.0, 0.0, -6.0]

    # Reset rotation
    rotation[:] = [0.0, 0.0, 0.0]

    # Reset scale
    scale[:] = [1.0, 1.0, 1.0]

    # Reset reflection
    reflection[:] = [1.0, 1.0, 1.0]

    # Declare shear variables as global to modify them
    global shear_xy
    global shear_xz
    global shear_yx
    global shear_yz
    global shear_zx
    global shear_zy

    # Reset shear values
    shear_xy = 0.0
    shear_xz = 0.0
    shear_yx = 0.0
    shear_yz = 0.0
    shear_zx = 0.0
    shear_zy = 0.0


# ------------------------------------------------------------
# Display instructions in terminal
# This function prints the controls to the console.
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
# This is where the main logic of the program resides.
# ------------------------------------------------------------

def main():

    # Declare shear variables as global to modify them
    global shear_xy
    global shear_xz
    global shear_yx

    # Initialize Pygame
    pygame.init()

    # Set the window caption
    pygame.display.set_caption(
        "3D OpenGL Transformation Project"
    )

    # Set the display mode
    pygame.display.set_mode(
        (WIDTH, HEIGHT),
        DOUBLEBUF | OPENGL
    )

    # --------------------------------------------------------
    # OpenGL setup
    # --------------------------------------------------------

    # Enable depth testing for 3D rendering
    glEnable(GL_DEPTH_TEST)

    # Set the depth function
    glDepthFunc(GL_LESS)

    # Set the background color
    glClearColor(
        0.05,
        0.05,
        0.08,
        1.0
    )

    # --------------------------------------------------------
    # Perspective projection
    # --------------------------------------------------------

    # Set the matrix mode to projection
    glMatrixMode(GL_PROJECTION)

    # Load the identity matrix
    glLoadIdentity()

    # Set up the perspective projection
    gluPerspective(
        45,             # Field of view
        WIDTH / HEIGHT, # Aspect ratio
        0.1,            # Near clipping plane
        100.0           # Far clipping plane
    )

    # Set the matrix mode back to modelview
    glMatrixMode(GL_MODELVIEW)

    # Print the controls to the console
    print_controls()

    # Create a clock object to control the frame rate
    clock = pygame.time.Clock()

    # Main loop flag
    running = True

    while running:

        # ----------------------------------------------------
        # Event handling
        # ----------------------------------------------------

        for event in pygame.event.get():

            # Quit the program if the window is closed
            if event.type == pygame.QUIT:
                running = False

            # Handle key presses
            if event.type == pygame.KEYDOWN:

                # Exit the program
                if event.key == K_ESCAPE:
                    running = False

                # Reset transformations
                elif event.key == K_r:
                    reset_transformations()

                # Reflect along the X axis
                elif event.key == K_1:
                    reflection[0] *= -1

                # Reflect along the Y axis
                elif event.key == K_2:
                    reflection[1] *= -1

                # Reflect along the Z axis
                elif event.key == K_3:
                    reflection[2] *= -1

        # ----------------------------------------------------
        # Continuous keyboard controls
        # ----------------------------------------------------

        # Get the state of all keyboard buttons
        keys = pygame.key.get_pressed()

        # Define the speeds for different transformations
        speed = 0.08
        rotation_speed = 2.0
        scale_speed = 0.02
        shear_speed = 0.02

        # ----------------------------------------------------
        # Translation controls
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
        # Rotation controls for X axis
        # ----------------------------------------------------

        if keys[K_UP]:
            rotation[0] += rotation_speed

        if keys[K_DOWN]:
            rotation[0] -= rotation_speed

        # ----------------------------------------------------
        # Rotation controls for Y axis
        # ----------------------------------------------------

        if keys[K_LEFT]:
            rotation[1] -= rotation_speed

        if keys[K_RIGHT]:
            rotation[1] += rotation_speed

        # ----------------------------------------------------
        # Rotation controls for Z axis
        # ----------------------------------------------------

        if keys[K_z]:
            rotation[2] += rotation_speed

        if keys[K_x]:
            rotation[2] -= rotation_speed

        # ----------------------------------------------------
        # Scaling controls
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
        # Shearing controls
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

        # Load the identity matrix
        glLoadIdentity()

        # ----------------------------------------------------
        # Draw coordinate system
        # ----------------------------------------------------

        draw_axes()

        # ----------------------------------------------------
        # Apply transformations
        # ----------------------------------------------------

        # Push the current matrix onto the stack
        glPushMatrix()

        # Apply all the transformations
        apply_transformations()

        # ----------------------------------------------------
        # Draw transformed cube
        # ----------------------------------------------------

        draw_cube()

        # Pop the matrix from the stack to remove the transformations
        glPopMatrix()

        # ----------------------------------------------------
        # Update display
        # ----------------------------------------------------

        # Update the full display surface to the screen
        pygame.display.flip()

        # Limit the frame rate to 60 frames per second
        clock.tick(60)

    # Quit Pygame
    pygame.quit()


# ------------------------------------------------------------
# Start program
# This is the entry point of the program.
# ------------------------------------------------------------

if __name__ == "__main__":
    main()