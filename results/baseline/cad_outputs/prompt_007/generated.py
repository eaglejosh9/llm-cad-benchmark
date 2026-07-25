OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_007/output.stl"

import cadquery as cq

# Define the dimensions of the cylinders and their positions
cylinder_radius = 5.0
cylinder_height = 20.0
positions = [
    (10, 10),
    (-10, 10),
    (-10, -10),
    (10, -10)
]

# Create the base workplane
result = cq.Workplane("XY")

# Add cylinders to the result
for x, y in positions:
    cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)
    result = result.union(cylinder.translate((x, y, 0)))

# Final object named 'result'

cq.exporters.export(result, OUTPUT_STL)
