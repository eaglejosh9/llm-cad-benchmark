OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_010/output.stl"

import cadquery as cq

# Define parameters
radius = 10.0
height = 20.0
sector_angle = 90.0  # Angle of the sector to remove in degrees

# Create a full cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Remove a vertical sector from the cylinder
sector_start_angle = -sector_angle / 2
sector_end_angle = sector_angle / 2
sector = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, height / 2))
    .circle(radius)
    .section(cq.Edge.makeLine((radius, 0), (radius * cq.cos(cq.radians(sector_start_angle)), radius * cq.sin(cq.radians(sector_start_angle)))))
    .section(cq.Edge.makeLine((radius, 0), (radius * cq.cos(cq.radians(sector_end_angle)), radius * cq.sin(cq.radians(sector_end_angle)))))
    .extrude(height)
)

# Subtract the sector from the cylinder to create the hollow band
result = cylinder.cut(sector)

cq.exporters.export(result, OUTPUT_STL)
