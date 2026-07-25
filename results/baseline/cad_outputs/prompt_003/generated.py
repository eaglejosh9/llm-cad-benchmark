OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_003/output.stl"

import cadquery as cq

# Define the dimensions
radius = 50
height = 100
thickness = 10

# Create a full cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Hollow out the cylinder
hollow_cylinder = cylinder.shell(-thickness)

# Cut the hollow cylinder lengthwise to create a half-pipe
half_pipe = hollow_cylinder.cut(
    cq.Workplane("YZ").rect(2 * radius, height).extrude(-radius)
)

result = half_pipe

cq.exporters.export(result, OUTPUT_STL)
