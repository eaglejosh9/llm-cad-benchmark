OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_053/output.stl"

import cadquery as cq

# Calculate the height of the cylinder
radius = 5.0
volume = 100.0
height = volume / (3.14159 * radius**2)

# Create the cylinder
result = cq.Workplane("XY").cylinder(height, radius)

cq.exporters.export(result, OUTPUT_STL)
