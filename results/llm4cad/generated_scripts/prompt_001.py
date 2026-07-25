OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_001.stl"

import cadquery as cq

# Define dimensions
cylinder_radius = 50.0
cylinder_height = 100.0
hex_hole_diameter = 20.0
wall_thickness = 3.0

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Create a hexagonal hole with the specified wall thickness
hex_hole_radius = hex_hole_diameter / 2 - wall_thickness
hex_hole_height = cylinder_height

# Position the hexagonal hole at the center of the cylinder
result = (
    result
    .faces(">Z")
    .workplane()
    .rect(hex_hole_diameter, hex_hole_diameter)
    .cutBlind(-hex_hole_height)
)

# The final object is now stored in 'result'

cq.exporters.export(result, OUTPUT_STL)
