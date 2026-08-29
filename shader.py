from OpenGL.GL import glCreateProgram, glAttachShader, glLinkProgram, glGetProgramiv, glGetProgramInfoLog, glDeleteProgram, glUseProgram, glGetUniformLocation, glUniformMatrix4fv, glUniform3f, glUniform1f, GL_TRUE, GL_FALSE, GL_LINK_STATUS
from OpenGL.GL import glCreateShader, glShaderSource, glCompileShader, glGetShaderiv, glGetShaderInfoLog, GL_VERTEX_SHADER, GL_FRAGMENT_SHADER, GL_COMPILE_STATUS

class Shader:
    def __init__(self, vertex_path, fragment_path):
        self.program = glCreateProgram()
        vertex_shader = self.compile_shader(vertex_path, GL_VERTEX_SHADER)
        fragment_shader = self.compile_shader(fragment_path, GL_FRAGMENT_SHADER)

        glAttachShader(self.program, vertex_shader)
        glAttachShader(self.program, fragment_shader)
        glLinkProgram(self.program)

        if not glGetProgramiv(self.program, GL_LINK_STATUS):
            raise Exception(f'Shader linking failed: {glGetProgramInfoLog(self.program).decode("utf-8")}')

    def compile_shader(self, path, shader_type):
        with open(path, 'r') as f:
            source = f.read()
        
        shader = glCreateShader(shader_type)
        glShaderSource(shader, source)
        glCompileShader(shader)

        if not glGetShaderiv(shader, GL_COMPILE_STATUS):
            raise Exception(f'Shader compilation failed for {path}: {glGetShaderInfoLog(shader).decode("utf-8")}')

        return shader

    def use(self):
        glUseProgram(self.program)

    def set_mat4(self, name, matrix):
        glUniformMatrix4fv(glGetUniformLocation(self.program, name), 1, GL_TRUE, matrix)

    def set_vec3(self, name, vector):
        glUniform3f(glGetUniformLocation(self.program, name), vector[0], vector[1], vector[2])

    def set_float(self, name, value):
        glUniform1f(glGetUniformLocation(self.program, name), value)

    def __del__(self):
        glDeleteProgram(self.program)