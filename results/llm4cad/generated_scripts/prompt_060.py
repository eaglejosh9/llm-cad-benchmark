OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_060.stl"

import cadquery as cq

# Define dimensions
teardrop_length = 50.0
teardrop_width = 20.0
large_hole_radius = 8.0
small_hole_radius = 4.0

# Create the teardrop shape using a parametric approach
def make_teardrop(length, width):
    # Create a base rectangle
    base = cq.Workplane("XY").box(length, width, 1)
    
    # Extrude and fillet to create a teardrop shape
    teardrop = base.extrude(-length).edges("|Z").fillet(width / 2)
    
    return teardrop

# Create the large hole near the broader end
def add_large_hole(teardrop, radius):
    hole_position = (teardrop_length - radius, teardrop_width / 2, 0)
    teardrop = teardrop.faces(">Z").workplane().hole(radius).translate(hole_position)
    return teardrop

# Create the small hole near the narrower end
def add_small_hole(teardrop, radius):
    hole_position = (radius, teardrop_width / 2, 0)
    teardrop = teardrop.faces(">Z").workplane().hole(radius).translate(hole_position)
    return teardrop

# Construct the final shape
result = make_teardrop(teardrop_length, teardrop_width)
result = add_large_hole(result, large_hole_radius)
result = add_small_hole(result, small_hole_radius)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
