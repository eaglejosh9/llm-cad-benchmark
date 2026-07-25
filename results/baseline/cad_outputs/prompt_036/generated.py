OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_036/output.stl"

import cadquery as cq

# Parameters
diameter = 32.0
pitch = 5.0
free_length = 55.0
wire_radius = 1.62

# Calculate the number of turns
num_turns = free_length / pitch

# Create a helical spring
result = (
    cq.Workplane("XY")
    .circle(wire_radius)
    .helix(diameter, height=free_length, pitch=pitch, divisions=int(num_turns * 10))
)

cq.exporters.export(result, OUTPUT_STL)
