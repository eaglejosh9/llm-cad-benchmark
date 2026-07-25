OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_024/output.stl"

import cadquery as cq

# Parameters
disk_radius = 50
disk_thickness = 10
hole_diameter = 4
num_holes = 10
cylinder_radius = 20
cylinder_height = 30
protrusion_radius = 5
protrusion_height = 10

# Create the disk base with holes
disk_base = cq.Workplane("XY").circle(disk_radius).extrude(disk_thickness)
for i in range(num_holes):
    angle = i * (2 * 3.14159) / num_holes  # Use math.pi or 3.14159 for pi
    hole_position = (disk_radius - hole_diameter / 2) * cq.Vector(cq.cos(angle), cq.sin(angle))
    disk_base = disk_base.faces(">Z").workplane().moveTo(hole_position.x, hole_position.y).circle(hole_diameter / 2).cutThruAll()

# Create the cylindrical assembly with semi-circular protrusions
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)
for i in range(num_holes):
    angle = i * (2 * 3.14159) / num_holes  # Use math.pi or 3.14159 for pi
    protrusion_position = cylinder_radius * cq.Vector(cq.cos(angle), cq.sin(angle))
    cylinder = cylinder.faces(">Z").workplane().moveTo(protrusion_position.x, protrusion_position.y).circle(protrusion_radius).extrude(protrusion_height)

# Combine the disk base and the cylindrical assembly
result = disk_base.union(cylinder)

cq.exporters.export(result, OUTPUT_STL)
