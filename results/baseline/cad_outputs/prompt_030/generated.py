OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_030/output.stl"

import cadquery as cq

# Define dimensions
base_width = 100
base_height = 50
base_thickness = 10
hole_diameter = 8
cutout_radius = 20
ring_radius = 15
ring_thickness = 3

# Create the base with rounded corners
result = cq.Workplane("XY").box(base_width, base_height, base_thickness).edges("|Z").fillet(5)

# Add holes to the base
for x in [-base_width/4, base_width/4]:
    for y in [-base_height/4, base_height/4]:
        result = result.faces(">Z").workplane().center(x, y).hole(hole_diameter)

# Create cutouts on the sides
cutout_offset = 10
for x in [-base_width/2 + cutout_radius + cutout_offset, base_width/2 - cutout_radius - cutout_offset]:
    result = result.faces(">Z").workplane().center(x, 0).circle(cutout_radius).extrude(-base_thickness)

# Create a central ring
ring_height = base_thickness
result = result.faces(">Z").workplane().center(0, 0).circle(ring_radius + ring_thickness/2).circle(ring_radius - ring_thickness/2).cutThruAll()

# Final object named 'result'

cq.exporters.export(result, OUTPUT_STL)
