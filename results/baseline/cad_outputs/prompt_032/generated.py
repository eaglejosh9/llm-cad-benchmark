OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_032/output.stl"

import cadquery as cq

# Define dimensions
outer_size = 50
inner_size = 30
thickness = 5

# Create the outer square frame
outer_frame = (
    cq.Workplane("XY")
    .box(outer_size, outer_size, thickness)
)

# Create the inner hollow structure
inner_structure = (
    cq.Workplane("XY")
    .box(inner_size, inner_size, thickness)
    .translate((0, 0, thickness / 2))
)

# Subtract the inner structure from the outer frame
result = outer_frame.cut(inner_structure)

cq.exporters.export(result, OUTPUT_STL)
