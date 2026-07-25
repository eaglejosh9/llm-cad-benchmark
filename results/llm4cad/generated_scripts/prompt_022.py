OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_022.stl"

import cadquery as cq

# Define dimensions
side_length = 50
small_square_side = 10
semi_cylinder_radius = 5
semi_cylinder_height = side_length - 2 * small_square_side

# Create the central square
central_square = cq.Workplane("XY").box(side_length, side_length, 1)

# Create smaller squares at each corner
corner_squares = (
    cq.Workplane("XY")
    .pushPoints([(small_square_side, small_square_side),
                 (side_length - small_square_side, small_square_side),
                 (small_square_side, side_length - small_square_side),
                 (side_length - small_square_side, side_length - small_square_side)])
    .box(small_square_side, small_square_side, 1)
)

# Create semi-cylindrical shapes along the sides
semi_cylinders = (
    cq.Workplane("XY")
    .pushPoints([(small_square_side + semi_cylinder_radius, side_length / 2),
                 (side_length - small_square_side - semi_cylinder_radius, side_length / 2),
                 (side_length / 2, small_square_side + semi_cylinder_radius),
                 (side_length / 2, side_length - small_square_side - semi_cylinder_radius)])
    .cylinder(semi_cylinder_height, semi_cylinder_radius)
)

# Combine all parts
result = central_square.union(corner_squares).union(semi_cylinders)

# The result is ready to be exported as STL externally

cq.exporters.export(result, OUTPUT_STL)
