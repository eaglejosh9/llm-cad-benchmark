OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_026.stl"

import cadquery as cq
import math

# Define dimensions
base_size = 50
cutout_size = 10
corner_hole_radius = 3
prism_height = 20
prism_width = 40
v_shape_angle = 60  # degrees

# Create the square base with a central cutout and four corner holes
base = cq.Workplane("XY").box(base_size, base_size, 1)
cutout = cq.Workplane("XY").circle(cutout_size / 2).extrude(1)
base = base.cut(cutout)

# Add corner holes
for i in range(4):
    angle = i * 90
    hole_position = (base_size / 2 - corner_hole_radius, base_size / 2 - corner_hole_radius)
    hole = cq.Workplane("XY").circle(corner_hole_radius).extrude(1)
    base = base.cut(hole.rotate((0, 0, 0), (0, 0, 1), angle))

# Create the rectangular prism with V-shaped sides and square top cutouts
prism = cq.Workplane("XY").box(prism_width, base_size, prism_height)

# Add V-shaped cuts to the sides
v_shape_cut = (
    cq.Workplane("YZ")
    .moveTo(0, -base_size / 2)
    .lineTo(prism_height * math.tan(math.radians(v_shape_angle)), base_size / 2)
    .close()
    .extrude(-prism_width)
)

# Apply V-shaped cuts to both sides
prism = prism.cut(v_shape_cut.rotate((0, 0, 0), (0, 1, 0), 90))
prism = prism.cut(v_shape_cut.rotate((0, 0, 0), (0, 1, 0), -90))

# Add square top cutouts
top_cutout = cq.Workplane("XY").box(base_size / 2, base_size / 2, 1)
prism = prism.cut(top_cutout.moveTo(-base_size / 4, -base_size / 4))
prism = prism.cut(top_cutout.moveTo(base_size / 4, base_size / 4))

# Connect the base to the prism
result = base.union(prism.translate((0, 0, 1)))

# The result is now ready for export as STL

cq.exporters.export(result, OUTPUT_STL)
