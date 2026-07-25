OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_014.stl"

import cadquery as cq

# Define parameters for the flattened cylinder
height = 10.0  # Height of the cylinder
radius = 5.0   # Radius of the cylinder
flatness = 2.0 # Amount to flatten the top and bottom faces

# Create a cylindrical shape
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Flatten the top and bottom faces
flattened_cylinder = (
    cylinder
    .faces(">Z")
    .fillet(flatness)
    .faces("<Z")
    .fillet(flatness)
)

# Assign the result to a variable named 'result'
result = flattened_cylinder

# The export will be handled externally via: 

cq.exporters.export(result, OUTPUT_STL)
