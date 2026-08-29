import pygame
from pygame.locals import *
from OpenGL.GL import *
import settings
import transformations as tf
from renderer import draw_scene, init_renderer
from objects import init_objects

from camera import Camera
from ui import draw_ui

def main():
    pygame.init()
    display = (settings.WIDTH, settings.HEIGHT)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    init_objects()
    init_renderer()
    pygame.display.set_caption("3D Transformation Laboratory")

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 24)
    grid_visible = True
    wireframe = False
    show_reference = False
    animate = False
    animation_angle = 0
    combined_mode = False
    transformation_history = []
    camera = Camera()

    # Environment settings
    is_night = False
    fog_enabled = True
    clouds_enabled = True

    glEnable(GL_DEPTH_TEST)

    mouse_down = False
    last_mouse_pos = None

    while True:
        # --- Event Loop (for single-press events) ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            
            # Mouse events for camera control
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    mouse_down = True
                    last_mouse_pos = pygame.mouse.get_pos()
                elif event.button == 4:  # Mouse wheel up
                    camera.zoom(-1)
                elif event.button == 5:  # Mouse wheel down
                    camera.zoom(1)
            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_down = False
            
            if event.type == pygame.MOUSEMOTION and mouse_down:
                x, y = pygame.mouse.get_pos()
                dx = x - last_mouse_pos[0]
                dy = y - last_mouse_pos[1]
                camera.rotate(dx * 0.5)
                camera.move_height(-dy * 0.1)
                last_mouse_pos = (x, y)

            # Keydown events for toggles and single actions
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c: # Toggle combined mode
                    combined_mode = not combined_mode
                    transformation_history.clear()
                    tf.reset_transformations()
                elif event.key == pygame.K_r: # Reset
                    if combined_mode:
                        transformation_history.clear()
                    else:
                        tf.reset_transformations()
                elif event.key == pygame.K_g: # Toggle grid
                    grid_visible = not grid_visible
                elif event.key == pygame.K_f: # Toggle wireframe
                    wireframe = not wireframe
                elif event.key == pygame.K_h: # Toggle reference
                    show_reference = not show_reference
                elif event.key == pygame.K_SPACE: # Toggle animation
                    animate = not animate
                elif event.key == pygame.K_n: # Toggle night
                    is_night = not is_night
                elif event.key == pygame.K_1: # Toggle clouds
                    clouds_enabled = not clouds_enabled

        # --- Continuous-Press Handling (every frame) ---
        if not animate:
            keys = pygame.key.get_pressed()
            # Translation
            if keys[pygame.K_LEFT]:
                if combined_mode: transformation_history.append(('translate', [-0.1, 0, 0]))
                else: tf.translation[0] -= 0.1
            if keys[pygame.K_RIGHT]:
                if combined_mode: transformation_history.append(('translate', [0.1, 0, 0]))
                else: tf.translation[0] += 0.1
            if keys[pygame.K_UP]:
                if combined_mode: transformation_history.append(('translate', [0, 0.1, 0]))
                else: tf.translation[1] += 0.1
            if keys[pygame.K_DOWN]:
                if combined_mode: transformation_history.append(('translate', [0, -0.1, 0]))
                else: tf.translation[1] -= 0.1
            
            # Rotation
            if keys[pygame.K_a]:
                if combined_mode: transformation_history.append(('rotate', ('y', -1)))
                else: tf.rotation[1] -= 1
            if keys[pygame.K_d]:
                if combined_mode: transformation_history.append(('rotate', ('y', 1)))
                else: tf.rotation[1] += 1
            if keys[pygame.K_w]:
                if combined_mode: transformation_history.append(('rotate', ('x', -1)))
                else: tf.rotation[0] -= 1
            if keys[pygame.K_s]:
                if combined_mode: transformation_history.append(('rotate', ('x', 1)))
                else: tf.rotation[0] += 1

            # Reflection (These are better as single-press, but keeping consistent with old code)
            if keys[pygame.K_7]:
                if combined_mode: transformation_history.append(('reflect', 0))
                else: tf.reflection[0] *= -1
            if keys[pygame.K_8]:
                if combined_mode: transformation_history.append(('reflect', 1))
                else: tf.reflection[1] *= -1
            if keys[pygame.K_9]:
                if combined_mode: transformation_history.append(('reflect', 2))
                else: tf.reflection[2] *= -1

            # Shearing
            if keys[pygame.K_u]:
                if combined_mode: transformation_history.append(('shear', ['xy', 0.1]))
                else: tf.shear_xy += 0.1
            if keys[pygame.K_j]:
                if combined_mode: transformation_history.append(('shear', ['xy', -0.1]))
                else: tf.shear_xy -= 0.1

        if animate:
            animation_angle += 1
            tf.rotation[1] = animation_angle

        # --- Rendering ---
        if is_night:
            glClearColor(0.0, 0.0, 0.1, 1.0)
        else:
            glClearColor(0.5, 0.7, 1.0, 1.0)

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        # The commented out sky rendering
        # if not is_night:
        #     draw_sky_gradient()
        #     draw_sun()
        # if clouds_enabled:
        #     draw_clouds()

        draw_scene(camera, grid_visible, wireframe, show_reference, combined_mode, transformation_history, is_night, fog_enabled, clouds_enabled)
        
        draw_ui(font, is_night, fog_enabled, clouds_enabled, combined_mode, transformation_history)
        pygame.display.flip()
        pygame.time.wait(10)

if __name__ == "__main__":
    main()