OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_057/output.stl"

import cadquery as cq

# Define the dimensions of the cylinder
radius = 10  # Example radius, adjust to meet mass requirements
height = 50   # Example height, adjust to meet mass requirements

# Create a cylinder
result = cq.Workplane("XY").cylinder(height, radius)

cq.exporters.export(result, OUTPUT_STL)
