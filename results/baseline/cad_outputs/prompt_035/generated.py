OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_035/output.stl"

import cadquery as cq

# Parameters
coil_diameter = 40.0
pitch = 6.0
free_length = 53.0
wire_radius = 1.61

# Calculate the number of coils
num_coils = free_length / pitch

# Create a single coil
coil = (
    cq.Workplane("XY")
    .circle(wire_radius)
    .extrude(pitch)
)

# Create the spring by sweeping the coil along a helix path
result = (
    cq.Workplane("XY")
    .circle(wire_radius)
    .sweep(
        cq.Sketch()
        .segment((0, 0), (coil_diameter / 2 * num_coils, free_length))
        .wire(),
        makeSolid=False,
        isFrenet=True
    )
)

# Finalize the spring by capping the ends
result = result.edges("|Z").fillet(wire_radius)

cq.exporters.export(result, OUTPUT_STL)
