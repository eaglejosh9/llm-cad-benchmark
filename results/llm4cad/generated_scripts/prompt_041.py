OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_041.stl"

import cadquery as cq

# Define dimensions
concrete_length = 100
concrete_width = 50
concrete_height = 30
hole_diameter = 8
num_holes_x = 4
num_holes_y = 2
hole_spacing_x = concrete_length / (num_holes_x + 1)
hole_spacing_y = concrete_width / (num_holes_y + 1)

# Create the base concrete block
result = cq.Workplane("XY").box(concrete_length, concrete_width, concrete_height)

# Add holes to the concrete block
for i in range(num_holes_x):
    for j in range(num_holes_y):
        hole_position_x = (i + 1) * hole_spacing_x
        hole_position_y = (j + 1) * hole_spacing_y
        result = result.faces(">Z").workplane().circle(hole_diameter / 2).cutThruAll()

# The final object is now assigned to 'result'

cq.exporters.export(result, OUTPUT_STL)
