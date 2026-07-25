OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_005/output.stl"

import cadquery as cq

# Define dimensions
length = 50
width = 20
height = 10
large_hole_radius = 8
small_hole_radius = 4
hole_distance_from_end = 5

# Create the teardrop shape
teardrop = (
    cq.Workplane("XY")
    .ellipse(width / 2, height)
    .revolve()
)

# Add the large hole near the broader end
large_hole = (
    cq.Workplane("XY")
    .circle(large_hole_radius)
    .translate((0, length - hole_distance_from_end, 0))
)

# Add the small hole near the narrower end
small_hole = (
    cq.Workplane("XY")
    .circle(small_hole_radius)
    .translate((0, hole_distance_from_end, 0))
)

# Subtract the holes from the teardrop shape
result = teardrop.cut(large_hole).cut(small_hole)

cq.exporters.export(result, OUTPUT_STL)
