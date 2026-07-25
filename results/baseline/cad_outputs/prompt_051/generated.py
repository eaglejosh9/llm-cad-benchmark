OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_051/output.stl"

import cadquery as cq

# Calculate the radius of the sphere based on the volume formula V = (4/3) * pi * r^3
volume = 100  # mm^3
radius = (3 * volume / (4 * 3.141592653589793)) ** (1/3)

# Create the sphere
result = cq.Workplane().sphere(radius)

cq.exporters.export(result, OUTPUT_STL)
