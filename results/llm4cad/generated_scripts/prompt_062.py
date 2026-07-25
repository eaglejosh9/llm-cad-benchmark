OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_062.stl"

import cadquery as cq

# Define dimensions
cube_size = 50
ball_radius = 10

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the ball
ball = cq.Workplane("XY").sphere(ball_radius).translate((cube_size/2, cube_size/2, cube_size/2))

# Subtract the ball from the cube to create the final object
result = cube.cut(ball)

cq.exporters.export(result, OUTPUT_STL)
