import pygame
import transformations as tf
from OpenGL.GL import glWindowPos2d, glDrawPixels, GL_RGBA, GL_UNSIGNED_BYTE

def draw_text(x, y, text, font):
    """Renders and displays text on the screen."""
    text_surface = font.render(text, True, (255, 255, 255, 255), (0, 0, 0, 0))
    text_data = pygame.image.tostring(text_surface, "RGBA", True)
    glWindowPos2d(x, y)
    glDrawPixels(text_surface.get_width(), text_surface.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, text_data)

def draw_ui(font, is_night, fog_enabled, clouds_enabled, combined_mode, transformation_history):
    """Draws the user interface."""
    y = 880
    draw_text(10, y, f"Mode: {'COMBINED' if combined_mode else 'IMMEDIATE'}", font)
    y -= 20

    if combined_mode:
        draw_text(10, y, f"History: {len(transformation_history)} transformations", font)
        y -= 20
        draw_text(10, y, "Translation: N/A (Combined)", font)
        y -= 20
        draw_text(10, y, "Rotation: N/A (Combined)", font)
        y -= 20
        draw_text(10, y, "Scale: N/A (Combined)", font)
        y -= 20
        draw_text(10, y, "Reflection: N/A (Combined)", font)
        y -= 20
        draw_text(10, y, "Shear: N/A (Combined)", font)
    else:
        draw_text(10, y, "TRANSFORMATIONS:", font)
        y -= 20
        draw_text(10, y, f"Translation: {tf.translation[0]:.2f}, {tf.translation[1]:.2f}, {tf.translation[2]:.2f}", font)
        y -= 20
        draw_text(10, y, f"Rotation: {tf.rotation[0]:.2f}, {tf.rotation[1]:.2f}, {tf.rotation[2]:.2f}", font)
        y -= 20
        draw_text(10, y, f"Scale: {tf.scale[0]:.2f}, {tf.scale[1]:.2f}, {tf.scale[2]:.2f}", font)
        y -= 20
        draw_text(10, y, f"Reflection: (X: {'On' if tf.reflection[0] == -1 else 'Off'}, Y: {'On' if tf.reflection[1] == -1 else 'Off'}, Z: {'On' if tf.reflection[2] == -1 else 'Off'})", font)
        y -= 20
        draw_text(10, y, f"Shear XY: {tf.shear_xy:.2f}", font)

    # Environment UI
    y -= 40 # Add a separator
    draw_text(10, y, "ENVIRONMENT:", font)
    y -= 20
    draw_text(10, y, f"Lighting: {'NIGHT' if is_night else 'DAY'}", font)
    y -= 20
    draw_text(10, y, f"Fog: {'ON' if fog_enabled else 'OFF'}", font)
    y -= 20
    draw_text(10, y, f"Clouds: {'ON' if clouds_enabled else 'OFF'}", font)