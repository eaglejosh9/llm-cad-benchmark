OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_051.stl"

import cadquery as cq

# Calculate the radius of the sphere
volume = 100  # mm^3
radius_cubed = (3 * volume) / (4 * 3.14159)
radius = radius_cubed ** (1/3)

# Create a sphere with the calculated radius
result = cq.Workplane("XY").sphere(radius)

cq.exporters.export(result, OUTPUT_STL)
