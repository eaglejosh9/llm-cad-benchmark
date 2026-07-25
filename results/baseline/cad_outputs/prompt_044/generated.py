OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_044/output.stl"

import cadquery as cq

# Create a vertical bar for the letter 't'
vertical_bar = cq.Workplane("XY").box(1, 10, 1)

# Create a horizontal bar for the top of the letter 't'
horizontal_bar = cq.Workplane("XY").box(5, 1, 1).translate((2, 4.5, 0))

# Combine both parts to form the letter 't'
result = vertical_bar.union(horizontal_bar)

cq.exporters.export(result, OUTPUT_STL)
