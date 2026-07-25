OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_059.stl"

import cadquery as cq

# Define dimensions
teardrop_length = 50.0
teardrop_width = 20.0
large_hole_radius = 5.0
small_hole_radius = 3.0

# Create the teardrop shape using a parametric approach
def create_teardrop(length, width):
    # Start with a sphere and cut off half to form a hemisphere
    sphere = cq.Workplane("XY").sphere(width / 2)
    hemisphere = sphere.cut(cq.Workplane("XY").box(length, width, width).translate((length / 2, 0, 0)))
    
    # Extrude the hemisphere along the X-axis to form the teardrop shape
    teardrop = hemisphere.extrude(-length)
    
    return teardrop

# Create the teardrop shape
teardrop_shape = create_teardrop(teardrop_length, teardrop_width)

# Add a large hole near the broader end
large_hole_position = (teardrop_length / 2 - 5, 0, 0)  # Slightly offset from the edge
teardrop_with_large_hole = teardrop_shape.cut(
    cq.Workplane("XY").circle(large_hole_radius).translate(large_hole_position)
)

# Add a small hole near the narrower end
small_hole_position = (-teardrop_length / 2 + 5, 0, 0)  # Slightly offset from the edge
result = teardrop_with_large_hole.cut(
    cq.Workplane("XY").circle(small_hole_radius).translate(small_hole_position)
)

# The final object is now assigned to 'result'

cq.exporters.export(result, OUTPUT_STL)
