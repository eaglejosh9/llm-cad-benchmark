OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_005.stl"

import cadquery as cq

# Define dimensions
length = 50.0
width = 20.0
height = 10.0
large_hole_radius = 8.0
small_hole_radius = 4.0

# Create the teardrop shape using a parametric approach
def create_teardrop(length, width, height):
    # Start with a box and fillet its edges to form a teardrop-like shape
    teardrop = cq.Workplane("XY").box(length, width, height)
    
    # Fillet the edges to make it more teardrop-like
    teardrop = teardrop.edges("|Z").fillet(height / 2.0)
    
    return teardrop

# Create the large hole near the broader end
def add_large_hole(teardrop, radius):
    hole_position = (length / 2.0, width / 2.0, height / 2.0)
    teardrop = teardrop.workplane(offset=height / 2.0).hole(radius)
    return teardrop

# Create the small hole near the narrower end
def add_small_hole(teardrop, radius):
    hole_position = (length / 4.0, width / 2.0, height / 2.0)
    teardrop = teardrop.workplane(offset=height / 2.0).moveTo(hole_position[0], hole_position[1]).hole(radius)
    return teardrop

# Construct the final object
result = create_teardrop(length, width, height)
result = add_large_hole(result, large_hole_radius)
result = add_small_hole(result, small_hole_radius)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
