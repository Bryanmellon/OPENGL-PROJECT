from OpenGL.GL import *
from OpenGL.GLU import *
from objects import draw_composite_object
import transformations as tf
from shader import Shader
import numpy as np
import settings

from PIL import Image

phong_shader = None
texture_id = None

def init_renderer():
    """Initializes the shader program and textures."""
    global phong_shader, texture_id
    phong_shader = Shader("shaders/phong.vert", "shaders/phong.frag")

    # Load texture
    texture_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture_id)
    # Set texture wrapping and filtering options
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    # Load image
    try:
        img = Image.open("textures/wall_texture.png")
        img_data = np.array(list(img.getdata()), np.uint8)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, img.width, img.height, 0, GL_RGB, GL_UNSIGNED_BYTE, img_data)
        glGenerateMipmap(GL_TEXTURE_2D)
    except FileNotFoundError:
        print("Error: textures/wall_texture.jpg not found.")
        # Create a placeholder texture if the file is not found
        placeholder_data = np.array([255, 0, 255] * 64 * 64, dtype=np.uint8).reshape((64, 64, 3))
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, 64, 64, 0, GL_RGB, GL_UNSIGNED_BYTE, placeholder_data)
    
    # Activate the shader program to set its uniforms
    phong_shader.use()
    # Set the texture sampler to use texture unit 0
    glUniform1i(glGetUniformLocation(phong_shader.program, "texture1"), 0)

def draw_scene(camera, grid_visible, wireframe, show_reference, combined_mode, transformation_history, is_night, fog_enabled, clouds_enabled):
    """Draws the entire scene using shaders and the fixed-function pipeline."""
    if phong_shader is None:
        print("Error: Renderer not initialized. Call init_renderer() first.")
        return

    # Set up view and projection matrices from the camera
    view = camera.get_view_matrix()
    projection = camera.get_projection_matrix()

    # --- Draw objects with shaders ---
    phong_shader.use()

    # Activate and bind texture
    glActiveTexture(GL_TEXTURE0)
    glBindTexture(GL_TEXTURE_2D, texture_id)

    # Set up model matrix (transformations) - calculate once for both pipelines
    model = tf.get_model_matrix(transformation_history if combined_mode else None)

    phong_shader.set_mat4("view", view)
    phong_shader.set_mat4("projection", projection)

    # Set up lighting
    light_pos = np.array([8.0, 8.0, -14.0])
    phong_shader.set_vec3("lightPos", light_pos)
    
    # The view position is the camera's position (used for specular lighting)
    cam_pos = np.linalg.inv(view)[:, 3]
    phong_shader.set_vec3("viewPos", cam_pos[:3])
    
    # Set material properties
    phong_shader.set_vec3("material.ambient", np.array([0.25, 0.05, 0.05]))
    phong_shader.set_vec3("material.diffuse", np.array([0.85, 0.20, 0.20]))
    phong_shader.set_vec3("material.specular", np.array([0.8, 0.8, 0.8]))
    phong_shader.set_float("material.shininess", 50.0)
    phong_shader.set_vec3("lightColor", np.array([1.0, 1.0, 1.0]))

    # Pass model matrix to shader
    phong_shader.set_mat4("model", model)

    # Draw the shader-based object
    if wireframe:
        glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    draw_composite_object()
    if wireframe:
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)

def cleanup_renderer():
    """Cleans up shader programs and textures."""
    global phong_shader, texture_id
    if phong_shader:
        phong_shader.delete()
    if texture_id:
        glDeleteTextures(1, [texture_id])