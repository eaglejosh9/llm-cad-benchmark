OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_022/output.stl"

import cadquery as cq

# Define dimensions
side_length = 10.0
small_square_side = 2.0
semicyl_radius = 1.0
semicyl_height = side_length - 2 * small_square_side

# Create the central square
central_square = cq.Workplane("XY").box(side_length, side_length, 1)

# Create smaller squares at the corners
small_squares = (
    cq.Workplane("XY")
    .pushPoints([(side_length / 2 + small_square_side / 2, side_length / 2 + small_square_side / 2),
                 (side_length / 2 - small_square_side / 2, side_length / 2 + small_square_side / 2),
                 (side_length / 2 + small_square_side / 2, side_length / 2 - small_square_side / 2),
                 (side_length / 2 - small_square_side / 2, side_length / 2 - small_square_side / 2)])
    .box(small_square_side, small_square_side, 1)
)

# Create semi-cylindrical shapes along the sides
semicylinders = (
    cq.Workplane("XY")
    .pushPoints([(side_length / 2 + semicyl_radius, side_length / 2),
                 (side_length / 2 - semicyl_radius, side_length / 2),
                 (side_length / 2, side_length / 2 + semicyl_radius),
                 (side_length / 2, side_length / 2 - semicyl_radius)])
    .cylinder(semicyl_height, semicyl_radius)
    .rotate((0, 0, 0), (1, 0, 0), 90)  # Rotate to make it semi-cylindrical
)

# Combine all parts
result = central_square.union(small_squares).union(semicylinders)

cq.exporters.export(result, OUTPUT_STL)
