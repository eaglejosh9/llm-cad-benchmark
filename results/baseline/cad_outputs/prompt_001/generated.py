OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_001/output.stl"

import cadquery as cq

# Define dimensions
cylinder_radius = 50
cylinder_height = 100
hole_radius = 20
wall_thickness = cylinder_radius - hole_radius

# Create the cylinder
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Create the hexagonal hole
hex_hole = (
    cq.Workplane("XY")
    .polygon(6, hole_radius)
    .extrude(-cylinder_height - wall_thickness)
)

# Subtract the hexagonal hole from the cylinder
result = cylinder.cut(hex_hole)

cq.exporters.export(result, OUTPUT_STL)
