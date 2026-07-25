OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_017/output.stl"

import cadquery as cq

# Dimensions
plate_width = 100
plate_height = 50
corner_radius = 5
hole_diameter = 8

# Create the base plate
result = cq.Workplane("XY").box(plate_width, plate_height, 1)

# Round the corners
result = result.edges("|Z and >X and >Y").fillet(corner_radius)
result = result.edges("|Z and <X and >Y").fillet(corner_radius)
result = result.edges("|Z and >X and <Y").fillet(corner_radius)
result = result.edges("|Z and <X and <Y").fillet(corner_radius)

# Add holes at each corner
result = result.faces(">Z").workplane().center(plate_width/2, plate_height/2).hole(hole_diameter)
result = result.faces(">Z").workplane().center(-plate_width/2, plate_height/2).hole(hole_diameter)
result = result.faces(">Z").workplane().center(plate_width/2, -plate_height/2).hole(hole_diameter)
result = result.faces(">Z").workplane().center(-plate_width/2, -plate_height/2).hole(hole_diameter)

# Extrude the plate to make it solid
result = result.extrude(1)

cq.exporters.export(result, OUTPUT_STL)
