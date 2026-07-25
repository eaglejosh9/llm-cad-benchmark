OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_033/output.stl"

import cadquery as cq

# Parameters
coil_diameter = 72.0  # mm
pitch = 6.0  # mm
free_length = 50.0  # mm

# Number of coils
num_coils = free_length / pitch

# Create a helical spring
result = (
    cq.Workplane("XY")
    .circle(coil_diameter / 2)
    .helix(pitch=pitch, height=free_length, divisions=int(num_coils))
)

cq.exporters.export(result, OUTPUT_STL)
