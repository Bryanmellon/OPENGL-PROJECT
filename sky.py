from OpenGL.GL import glBegin, glEnd, glColor3f, glVertex3f, GL_QUADS, GL_TRIANGLE_FAN, glPushMatrix, glPopMatrix, glTranslatef, glRotatef, glScalef, glNormal3f
from OpenGL.GLU import gluSphere, gluNewQuadric
import math

def draw_sky_gradient():
    """Draws a sky gradient from blue to a lighter color at the horizon."""
    glBegin(GL_QUADS)
    # Top color (deep blue)
    glColor3f(0.0, 0.0, 0.5)
    glVertex3f(-15.0, 10.0, -15.0)
    glVertex3f(15.0, 10.0, -15.0)
    # Bottom color (light blue)
    glColor3f(0.5, 0.7, 1.0)
    glVertex3f(15.0, -1.0, -15.0)
    glVertex3f(-15.0, -1.0, -15.0)
    glEnd()

def draw_sun():
    """Draws a sun in the sky."""
    glPushMatrix()
    glColor3f(1.0, 1.0, 0.0)
    glTranslatef(8.0, 8.0, -14.0)
    quad = gluNewQuadric()
    gluSphere(quad, 1.0, 32, 32)
    glPopMatrix()

def draw_cloud(x, y, z, scale):
    """Draws a single cloud made of spheres."""
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(scale, scale, scale)
    glColor3f(1.0, 1.0, 1.0)
    
    # Cloud body
    glPushMatrix()
    glTranslatef(0, 0, 0)
    quad = gluNewQuadric()
    gluSphere(quad, 1.0, 16, 16)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(1, 0.5, 0)
    glScalef(0.7, 0.7, 0.7)
    quad = gluNewQuadric()
    gluSphere(quad, 1.0, 16, 16)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(-1, 0.3, 0.2)
    glScalef(0.8, 0.8, 0.8)
    quad = gluNewQuadric()
    gluSphere(quad, 1.0, 16, 16)
    glPopMatrix()

    glPopMatrix()

def draw_clouds():
    """Draws multiple clouds at different positions and depths."""
    # Near clouds
    draw_cloud(-5, 5, -10, 1.5)
    draw_cloud(7, 6, -8, 1.2)

    # Medium-distance clouds
    draw_cloud(-10, 4, -15, 2.0)
    draw_cloud(12, 5, -16, 1.8)

    # Distant clouds
    draw_cloud(15, 7, -20, 2.5)
    draw_cloud(-18, 6, -22, 2.2)