OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_062/output.stl"

import cadquery as cq

# Define dimensions
cube_size = 10
ball_radius = cube_size / 2 + 5

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the metal ball
ball = cq.Workplane("XY").sphere(ball_radius).translate((0, 0, ball_radius))

# Combine the cube and the ball
result = cube.union(ball)

cq.exporters.export(result, OUTPUT_STL)
