OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_014/output.stl"

import cadquery as cq

# Define the parameters for the flattened cylinder
radius = 10.0
height = 20.0
flattening_factor = 5.0

# Create a cylinder and then flatten it
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(height)
    .faces(">Z")
    .shell(-flattening_factor)
)

cq.exporters.export(result, OUTPUT_STL)
