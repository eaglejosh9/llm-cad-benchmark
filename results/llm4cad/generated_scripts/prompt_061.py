OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_061.stl"

import cadquery as cq

# Define dimensions
cube_size = 10  # Size of the ice cube
ball_radius = 15  # Radius of the metal ball (larger than the cube)

# Create the ice cube
ice_cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the metal ball
metal_ball = cq.Workplane("XY").sphere(ball_radius)

# Combine the ice cube and the metal ball using union
result = ice_cube.union(metal_ball)

cq.exporters.export(result, OUTPUT_STL)
