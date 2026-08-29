import math
import numpy as np
from OpenGL.GLU import gluLookAt

class Camera:
    def __init__(self):
        self.center = [0, 0, 0]
        self.radius = 15.0
        self.angle = 0.0
        self.height = 5.0
        self.eye = np.array([0,0,0], dtype=np.float32)
        self.target = np.array([0,0,0], dtype=np.float32)
        self.up = np.array([0,1,0], dtype=np.float32)

    def rotate(self, da):
        self.angle += da

    def zoom(self, dr):
        self.radius += dr
        if self.radius < 1.0:
            self.radius = 1.0

    def move_height(self, dh):
        self.height += dh

    def get_view_matrix(self):
        """Returns the view matrix for the current camera position."""
        x = self.center[0] + self.radius * math.sin(math.radians(self.angle))
        z = self.center[2] + self.radius * math.cos(math.radians(self.angle))
        y = self.center[1] + self.height
        
        self.eye = np.array([x, y, z], dtype=np.float32)
        self.target = np.array(self.center, dtype=np.float32)
        
        # Create a LookAt matrix using NumPy
        forward = self.target - self.eye
        forward /= np.linalg.norm(forward)
        
        side = np.cross(forward, self.up)
        side /= np.linalg.norm(side)
        
        up_vec = np.cross(side, forward)
        
        view_matrix = np.identity(4, dtype=np.float32)
        view_matrix[0, 0:3] = side
        view_matrix[1, 0:3] = up_vec
        view_matrix[2, 0:3] = -forward
        view_matrix[0, 3] = -np.dot(side, self.eye)
        view_matrix[1, 3] = -np.dot(up_vec, self.eye)
        view_matrix[2, 3] = np.dot(forward, self.eye)
        
        return view_matrix

    def get_projection_matrix(self, width=1600, height=900, fov=45, near=0.1, far=100.0):
        """Returns a perspective projection matrix."""
        if height == 0:
            height = 1
        aspect = width / height
        
        f = 1.0 / math.tan(math.radians(fov) / 2)
        
        projection_matrix = np.array([
            [f / aspect, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, (far + near) / (near - far), (2 * far * near) / (near - far)],
            [0, 0, -1, 0]
        ], dtype=np.float32)
        
        return projection_matrix