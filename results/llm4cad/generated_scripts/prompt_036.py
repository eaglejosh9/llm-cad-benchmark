OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_036.stl"

import cadquery as cq

# Define parameters
diameter = 32.0  # mm
pitch = 5.0      # mm
free_length = 55.0  # mm
wire_radius = 1.62  # mm

# Calculate the number of turns in the spring
num_turns = free_length / pitch

# Create a wire profile for the spring
wire_profile = cq.Workplane("YZ").circle(wire_radius)

# Define the helix path using parametric equations
def helix_path(t):
    x = (diameter / 2) * t
    y = (diameter / 2) * t
    z = pitch * t
    return [x, y, z]

# Create a path for sweeping
path = cq.Workplane("XY").parametricCurve(helix_path, start=0, stop=num_turns)

# Extrude the wire profile along the helix path to form the spring
result = wire_profile.sweep(path)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
