OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_004/output.stl"

import cadquery as cq

# Define the size of the hexagonal plate
size = 10.0

# Create a square hexagonal plate
result = (
    cq.Workplane("XY")
    .rect(size, size)
    .extrude(1.0)
)

cq.exporters.export(result, OUTPUT_STL)
