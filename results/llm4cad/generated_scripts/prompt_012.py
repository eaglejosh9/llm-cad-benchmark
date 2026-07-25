OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_012.stl"

import cadquery as cq

# Define dimensions
pipe_diameter = 10  # Diameter of the pipe
pipe_length = 50    # Length of the pipe
spacing = 20       # Spacing between the two pipes

# Create a single pipe
single_pipe = (
    cq.Workplane("XY")
    .circle(pipe_diameter / 2)
    .extrude(pipe_length)
)

# Create two parallel pipes with specified spacing and combine them into a compound
pipe1 = single_pipe.translate((-spacing / 2, 0, 0))
pipe2 = single_pipe.translate((spacing / 2, 0, 0))

result = cq.Compound.makeCompound([pipe1.val(), pipe2.val()])

# The result is now a compound of two pipes

cq.exporters.export(result, OUTPUT_STL)
