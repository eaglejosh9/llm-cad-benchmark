OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_034.stl"

import cadquery as cq

# Parameters
wire_radius = 2.58 / 2  # Radius of the wire (half of the diameter)
coil_diameter = 82      # Diameter of the coil
free_length = 39        # Free length of the spring
pitch = 6               # Pitch between coils

# Calculate the number of turns
num_turns = free_length / pitch

# Create a helix by rotating and translating a circle along its axis
result = cq.Workplane("XY").circle(wire_radius).extrude(free_length)

# Assign the result to the variable 'result'
result = result

# The export will be handled externally via 

cq.exporters.export(result, OUTPUT_STL)
