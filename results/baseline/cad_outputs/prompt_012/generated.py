OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_012/output.stl"

import cadquery as cq

# Define the dimensions of the pipes
pipe_radius = 5
pipe_length = 100
distance_between_pipes = 20

# Create a single pipe
single_pipe = cq.Workplane("XY").circle(pipe_radius).extrude(pipe_length)

# Create two parallel pipes
result = (
    cq.Assembly()
    .add(single_pipe, name="pipe1", loc=cq.Location(cq.Vector(-distance_between_pipes / 2, 0, 0)))
    .add(single_pipe, name="pipe2", loc=cq.Location(cq.Vector(distance_between_pipes / 2, 0, 0)))
)

cq.exporters.export(result, OUTPUT_STL)
