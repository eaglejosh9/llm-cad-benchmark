OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_056.stl"

import cadquery as cq

# Calculate the radius of the sphere
mass = 100  # kg
density = 10  # kg/mm^3
volume = mass / density  # mm^3
radius = (3 * volume / (4 * 3.141592653589793)) ** (1/3)

# Create the sphere using CadQuery
result = cq.Workplane("XY").sphere(radius)

cq.exporters.export(result, OUTPUT_STL)
