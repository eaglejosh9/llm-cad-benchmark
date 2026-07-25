OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_059/output.stl"

import cadquery as cq

# Define dimensions
length = 50
width = 20
height = 10
large_hole_radius = 8
small_hole_radius = 4
hole_depth = 6

# Create the teardrop shape
teardrop = (
    cq.Workplane("XY")
    .ellipse(width / 2, height)
    .revolve(360, (0, 0), (1, 0))
)

# Add the large hole near the broader end
large_hole = (
    cq.Workplane("XY")
    .circle(large_hole_radius)
    .extrude(-hole_depth)
    .translate((length / 2 - large_hole_radius, 0, 0))
)

# Add the small hole near the narrower end
small_hole = (
    cq.Workplane("XY")
    .circle(small_hole_radius)
    .extrude(-hole_depth)
    .translate((-length / 2 + small_hole_radius, 0, 0))
)

# Combine the shapes and subtract the holes
result = teardrop.cut(large_hole).cut(small_hole)

cq.exporters.export(result, OUTPUT_STL)
