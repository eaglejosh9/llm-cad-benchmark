OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_038.stl"

import cadquery as cq

# Define parameters for the circular object (cylinder)
radius = 10.0  # Radius of the cylinder
height = 20.0  # Height of the cylinder

# Create a cylinder using CadQuery
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(height)
)

# The 'result' variable now holds the 3D object

cq.exporters.export(result, OUTPUT_STL)
