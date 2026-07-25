OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_019/output.stl"

import cadquery as cq

# Define the size of the hexagon and the height of the prism
hex_size = 10
height = 20

# Create a hexagonal prism with an open hollow center
result = (
    cq.Workplane("XY")
    .polygon(6, hex_size)
    .extrude(height)
    .faces(">Z")
    .shell(-5)  # Hollow the center by creating a shell
)

cq.exporters.export(result, OUTPUT_STL)
