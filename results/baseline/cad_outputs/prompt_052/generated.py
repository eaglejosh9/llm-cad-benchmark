OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_052/output.stl"

import cadquery as cq

# Calculate the radius of the sphere based on the volume
volume = 250  # mm^3
radius = (3 * volume / (4 * 3.14159)) ** (1/3)

# Create a sphere with the calculated radius
result = cq.Workplane().sphere(radius)

cq.exporters.export(result, OUTPUT_STL)
