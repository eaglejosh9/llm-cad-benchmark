OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_006.stl"

import cadquery as cq

# Define dimensions
cylinder_radius = 50
cylinder_height = 100
square_hole_side_length = 20

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Cut a square hole through the cylinder from top to bottom
result = result.faces(">Z").workplane().rect(square_hole_side_length, square_hole_side_length).cutBlind(-cylinder_height)

# The final object is now stored in 'result'

cq.exporters.export(result, OUTPUT_STL)
