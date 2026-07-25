OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_045/output.stl"

import cadquery as cq

# Define the dimensions of the pipe fitting
outer_diameter = 50
inner_diameter = 40
length = 100
fillet_radius = 2

# Create a cylinder for the outer part of the pipe fitting
outer_pipe = cq.Workplane("XY").cylinder(length, outer_diameter / 2)

# Create a cylinder for the inner part of the pipe fitting
inner_pipe = cq.Workplane("XY").cylinder(length, inner_diameter / 2)

# Subtract the inner cylinder from the outer cylinder to create the hollow pipe
pipe_fitting = outer_pipe.cut(inner_pipe)

# Add fillets to the edges of the pipe fitting
result = pipe_fitting.edges("|Z").fillet(fillet_radius)

cq.exporters.export(result, OUTPUT_STL)
