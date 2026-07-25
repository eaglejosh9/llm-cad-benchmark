OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_047.stl"

import cadquery as cq

# Define dimensions
outer_diameter = 50.0
inner_diameter = 10.0
height = 100.0

# Create the outer cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Create the inner hole
hole = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(-height)  # Negative height to create a hole
)

# Cut the hole into the outer cylinder
result = result.cut(hole)

# The final object is now stored in 'result'

cq.exporters.export(result, OUTPUT_STL)
