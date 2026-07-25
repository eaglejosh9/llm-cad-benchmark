OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_013/output.stl"

import cadquery as cq

# Define the dimensions
width = 10
height = 5
thickness = 2

# Create the base of the T-shape
base = (
    cq.Workplane("XY")
    .rect(width, thickness)
    .extrude(height)
)

# Create the vertical part of the T-shape
vertical_part = (
    cq.Workplane("YZ")
    .rect(thickness, height)
    .translate((width / 2 - thickness / 2, 0, 0))
    .extrude(-width)
)

# Combine the base and the vertical part
result = base.union(vertical_part)

cq.exporters.export(result, OUTPUT_STL)
