OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_030.stl"

import cadquery as cq

# Define dimensions
base_length = 100
base_width = 50
base_height = 10
hole_diameter = 8
cutout_radius = 20
ring_thickness = 3
ring_inner_radius = 15
ring_outer_radius = 25

# Create the base with rounded corners
result = cq.Workplane("XY").box(base_length, base_width, base_height).edges("|Z").fillet(5)

# Add holes to the base
for x in [-base_length/4, base_length/4]:
    for y in [-base_width/4, base_width/4]:
        result = result.faces(">Z").workplane().center(x, y).hole(hole_diameter)

# Create rounded cutouts on the sides
result = result.faces("<Z").workplane().center(-base_length/2 + 10, 0).rect(30, base_width - 20).cutThruAll()
result = result.faces("<Z").workplane().center(base_length/2 - 10, 0).rect(30, base_width - 20).cutThruAll()

# Add a central ring
ring = cq.Workplane("XY").circle(ring_outer_radius).extrude(ring_thickness)
ring_inner = cq.Workplane("XY").circle(ring_inner_radius).extrude(ring_thickness)
ring = ring.cut(ring_inner)

result = result.union(ring.translate((0, 0, base_height/2 + ring_thickness/2)))

# The final object is now stored in the variable 'result'

cq.exporters.export(result, OUTPUT_STL)
