OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_042/output.stl"

import cadquery as cq

# Define the parameters for the rings
ring_radius = 10
ring_thickness = 2
ring_separation = 5

# Create four rings and position them
rings = []
for i in range(4):
    ring = (
        cq.Workplane("XY")
        .circle(ring_radius)
        .extrude(ring_thickness)
        .translate((i * (ring_radius + ring_separation), 0, 0))
    )
    rings.append(ring)

# Combine all the rings into a single object
result = cq.Compound.makeCompound([r.wrapped for r in rings])

cq.exporters.export(result, OUTPUT_STL)
