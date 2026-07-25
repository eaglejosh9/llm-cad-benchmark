OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_043.stl"

import cadquery as cq

# Define dimensions
disc_radius = 50
central_hole_radius = 10
surrounding_holes_radius = 3
surrounding_holes_distance = 20

# Create the main disc
disc = cq.Workplane("XY").circle(disc_radius).extrude(1)

# Cut out the central hole
disc = disc.faces(">Z").workplane().circle(central_hole_radius).cutThruAll()

# Define positions for the four surrounding holes
positions = [
    (surrounding_holes_distance, 0),
    (-surrounding_holes_distance, 0),
    (0, surrounding_holes_distance),
    (0, -surrounding_holes_distance)
]

# Cut out the surrounding holes
for pos in positions:
    disc = disc.faces(">Z").workplane().center(pos[0], pos[1]).circle(surrounding_holes_radius).cutThruAll()

# Assign the final object to 'result'
result = disc

cq.exporters.export(result, OUTPUT_STL)
