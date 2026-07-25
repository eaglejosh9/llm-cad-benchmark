OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_010.stl"

import cadquery as cq

# Define parameters
outer_radius = 50
inner_radius = 30
height = 100
sector_angle = 90  # Angle of the sector to remove in degrees

# Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Create the inner cylinder
inner_cylinder = cq.Workplane("XY").circle(inner_radius).extrude(height)

# Create a circular sector to remove from the outer cylinder
sector = (
    cq.Workplane("XY")
    .rect(2 * outer_radius, height)
    .vertices()
    .fillet(outer_radius)  # Fillet the vertices of the rectangle
    .rotate((0, 0, 0), (0, 1, 0), -sector_angle / 2)
)

# Extrude the sector to match the height of the cylinder
sector = sector.extrude(height)

# Remove the sector from the outer cylinder
hollow_cylinder = outer_cylinder.cut(sector)

# Subtract the inner cylinder to make it hollow
result = hollow_cylinder.cut(inner_cylinder)

cq.exporters.export(result, OUTPUT_STL)
