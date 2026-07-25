OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_050/output.stl"

import cadquery as cq

# Define the radius and height of each ring
ring_radius = 10
ring_height = 2

# Create three rings with the same scale
ring1 = cq.Workplane("XY").circle(ring_radius).extrude(ring_height)
ring2 = cq.Workplane("XY").circle(ring_radius).extrude(ring_height).translate((0, 0, ring_height))
ring3 = cq.Workplane("XY").circle(ring_radius).extrude(ring_height).translate((0, 0, 2 * ring_height))

# Combine the rings into a single object
result = ring1.union(ring2).union(ring3)

cq.exporters.export(result, OUTPUT_STL)
