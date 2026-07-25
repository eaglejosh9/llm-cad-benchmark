OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_056/output.stl"

import cadquery as cq

# Define the density and mass of the sphere
density = 10  # kg/mm^3
mass = 100    # kg

# Calculate the radius of the sphere
volume = mass / density  # mm^3
radius = (3 * volume / (4 * 3.141592653589793)) ** (1/3)  # mm

# Create the sphere
result = cq.Workplane("XY").sphere(radius)

cq.exporters.export(result, OUTPUT_STL)
