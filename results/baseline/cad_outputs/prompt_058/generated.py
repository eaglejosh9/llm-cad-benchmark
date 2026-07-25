OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_058/output.stl"

import cadquery as cq

# Define the dimensions of the cylinder
radius = 50  # in mm, assuming a density of 1.2 g/cm^3 for plastic
height = 100  # in mm

# Create the cylinder
result = cq.Workplane("XY").cylinder(height, radius)

cq.exporters.export(result, OUTPUT_STL)
