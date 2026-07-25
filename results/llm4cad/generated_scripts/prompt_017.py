OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_017.stl"

import cadquery as cq

# Define dimensions
plate_width = 100  # Width of the plate
plate_height = 50   # Height of the plate
corner_radius = 5    # Radius for rounding corners
hole_diameter = 8    # Diameter of the holes at each corner

# Create a rectangular plate
result = cq.Workplane("XY").box(plate_width, plate_height, 1)

# Round the corners
result = result.edges("|Z and >X and >Y").fillet(corner_radius)
result = result.edges("|Z and <X and >Y").fillet(corner_radius)
result = result.edges("|Z and >X and <Y").fillet(corner_radius)
result = result.edges("|Z and <X and <Y").fillet(corner_radius)

# Add circular holes at each corner
result = result.faces(">Z").workplane().hole(hole_diameter, center=(plate_width/2, plate_height/2))
result = result.faces(">Z").workplane().hole(hole_diameter, center=(-plate_width/2, plate_height/2))
result = result.faces(">Z").workplane().hole(hole_diameter, center=(plate_width/2, -plate_height/2))
result = result.faces(">Z").workplane().hole(hole_diameter, center=(-plate_width/2, -plate_height/2))

# The final object is now assigned to 'result'

cq.exporters.export(result, OUTPUT_STL)
