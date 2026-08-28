import numpy as np
import math

# Default transformation state
translation = [0.0, 0.0, 0.0]
rotation = [0.0, 0.0, 0.0]  # Euler angles in degrees
scale = [1.0, 1.0, 1.0]
reflection = [1.0, 1.0, 1.0] # Use 1 for no reflection, -1 for reflection
shear_xy = 0.0

def reset_transformations():
    """Resets all transformation values to their defaults."""
    global translation, rotation, scale, reflection, shear_xy
    translation = [0.0, 0.0, 0.0]
    rotation = [0.0, 0.0, 0.0]
    scale = [1.0, 1.0, 1.0]
    reflection = [1.0, 1.0, 1.0]
    shear_xy = 0.0

def get_model_matrix(history=None):
    """Computes the model matrix from the current transformation state or a history."""
    model = np.identity(4, dtype=np.float32)

    if history:
        # Apply transformations from history for combined mode
        for op, args in history:
            if op == 'translate':
                trans_mat = np.identity(4, dtype=np.float32)
                trans_mat[0, 3] = args[0]
                trans_mat[1, 3] = args[1]
                trans_mat[2, 3] = args[2]
                model = trans_mat @ model
            elif op == 'rotate':
                axis, angle = args
                angle = math.radians(angle)
                if axis == 'x':
                    rot_mat = np.array([
                        [1, 0, 0, 0],
                        [0, math.cos(angle), -math.sin(angle), 0],
                        [0, math.sin(angle), math.cos(angle), 0],
                        [0, 0, 0, 1]], dtype=np.float32)
                elif axis == 'y':
                    rot_mat = np.array([
                        [math.cos(angle), 0, math.sin(angle), 0],
                        [0, 1, 0, 0],
                        [-math.sin(angle), 0, math.cos(angle), 0],
                        [0, 0, 0, 1]], dtype=np.float32)
                model = rot_mat @ model
            elif op == 'reflect':
                reflect_mat = np.identity(4, dtype=np.float32)
                reflect_mat[args, args] = -1
                model = reflect_mat @ model
            elif op == 'shear':
                shear_mat = np.identity(4, dtype=np.float32)
                if args[0] == 'xy':
                    shear_mat[0, 1] = args[1]
                model = shear_mat @ model
        return model

    # If not in combined mode, use the global state
    # 1. Scale
    scale_mat = np.diag(scale + [1.0]).astype(np.float32)
    model = scale_mat @ model

    # 2. Shear
    shear_mat = np.identity(4, dtype=np.float32)
    shear_mat[0, 1] = shear_xy
    model = shear_mat @ model

    # 3. Rotation
    rx, ry, rz = [math.radians(deg) for deg in rotation]
    rot_x = np.array([
        [1, 0, 0, 0],
        [0, math.cos(rx), -math.sin(rx), 0],
        [0, math.sin(rx), math.cos(rx), 0],
        [0, 0, 0, 1]], dtype=np.float32)
    rot_y = np.array([
        [math.cos(ry), 0, math.sin(ry), 0],
        [0, 1, 0, 0],
        [-math.sin(ry), 0, math.cos(ry), 0],
        [0, 0, 0, 1]], dtype=np.float32)
    model = rot_y @ rot_x @ model

    # 4. Reflection
    reflect_mat = np.diag(reflection + [1.0]).astype(np.float32)
    model = reflect_mat @ model

    # 5. Translation
    trans_mat = np.identity(4, dtype=np.float32)
    trans_mat[0, 3] = translation[0]
    trans_mat[1, 3] = translation[1]
    trans_mat[2, 3] = translation[2]
    model = trans_mat @ model
    
    return model