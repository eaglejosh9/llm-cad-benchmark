OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_024.stl"

import cadquery as cq
import math

# Parameters
disk_radius = 50.0
disk_thickness = 10.0
hole_diameter = 4.0
num_holes = 10
cylinder_height = 20.0
cylinder_radius = 30.0
protrusion_radius = 5.0

# Create the disk base with holes
disk_base = cq.Workplane("XY").circle(disk_radius).extrude(disk_thickness)
for i in range(num_holes):
    angle = i * (360 / num_holes)
    hole_position = cq.Vector(disk_radius * math.cos(math.radians(angle)), disk_radius * math.sin(math.radians(angle)))
    disk_base = disk_base.faces(">Z").workplane().moveTo(hole_position.x, hole_position.y).circle(hole_diameter/2).cutThruAll()

# Create the cylindrical assembly with semi-circular protrusions
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)
for i in range(num_holes):
    angle = i * (360 / num_holes)
    hole_position = cq.Vector(cylinder_radius * math.cos(math.radians(angle)), cylinder_radius * math.sin(math.radians(angle)))
    semi_circle_protrusion = (
        cq.Workplane("XY")
        .moveTo(hole_position.x, hole_position.y)
        .circle(protrusion_radius)
        .workplane(offset=cylinder_height/2)
        .spline([(hole_position.x + protrusion_radius, hole_position.y), (hole_position.x, hole_position.y - protrusion_radius)])
        .close()
        .extrude(cylinder_height)
    )
    cylinder = cylinder.union(semi_circle_protrusion)

# Combine the disk base and the cylindrical assembly
result = disk_base.union(cylinder)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
