from OpenGL.GL import glPolygonMode, GL_FRONT_AND_BACK, GL_LINE, GL_FILL
from objects import draw_composite_object
import transformations as tf
from sky import draw_sky_gradient, draw_sun, draw_clouds
from shader import Shader
import numpy as np

phong_shader = None

def init_renderer():
    """Initializes the shader program."""
    global phong_shader
    phong_shader = Shader("shaders/phong.vert", "shaders/phong.frag")

def draw_scene(camera, grid_visible, wireframe, show_reference, combined_mode, transformation_history, is_night, fog_enabled, clouds_enabled):
    """Draws the entire scene using shaders."""
    if phong_shader is None:
        print("Error: Renderer not initialized. Call init_renderer() first.")
        return

    # Draw sky, sun, and clouds first
    # if not is_night:
    #     draw_sky_gradient()
    #     draw_sun()
    # if clouds_enabled:
    #     draw_clouds()

    # Use the shader program
    phong_shader.use()

    # Set up view and projection matrices from the camera
    view = camera.get_view_matrix()
    projection = camera.get_projection_matrix()
    phong_shader.set_mat4("view", view)
    phong_shader.set_mat4("projection", projection)

    # Set up lighting
    light_pos = np.array([8.0, 8.0, -14.0])
    phong_shader.set_vec3("lightPos", light_pos)
    
    # Set view position from camera
    cam_pos = np.linalg.inv(view)[:, 3]
    phong_shader.set_vec3("viewPos", cam_pos[:3])
    
    phong_shader.set_vec3("objectColor", np.array([1.0, 0.5, 0.31]))

    # Set up model matrix (transformations)
    model = tf.get_model_matrix(transformation_history if combined_mode else None)
    phong_shader.set_mat4("model", model)

    # Draw the object
    if wireframe:
        glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    draw_composite_object()
    if wireframe:
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)