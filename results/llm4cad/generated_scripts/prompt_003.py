OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_003.stl"

import cadquery as cq

# Define dimensions
radius = 50  # Radius of the cylinder
height = 100  # Height of the cylinder
thickness = 10  # Thickness of the wall

# Create a full cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Hollow out the cylinder to create the thickness
hollow_cylinder = cylinder.shell(-thickness)

# Cut the hollow cylinder lengthwise to form a half-pipe
half_pipe = hollow_cylinder.cut(
    cq.Workplane("YZ").center(0, height / 2).circle(radius - thickness).extrude(height)
)

# Assign the result to the variable 'result'
result = half_pipe

# The export will be handled externally via: 

cq.exporters.export(result, OUTPUT_STL)
