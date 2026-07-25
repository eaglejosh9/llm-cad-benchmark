OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_042.stl"

import cadquery as cq

# Define parameters for the rings
ring_params = [
    {'radius': 10, 'thickness': 2},
    {'radius': 15, 'thickness': 3},
    {'radius': 20, 'thickness': 4},
    {'radius': 25, 'thickness': 5}
]

# Create the base object
result = cq.Workplane("XY")

# Add each ring to the result
for i, params in enumerate(ring_params):
    ring = (
        cq.Workplane("XY")
        .circle(params['radius'])
        .extrude(params['thickness'])
        .translate((0, 0, i * (params['thickness'] + 1)))
    )
    result = result.union(ring)

# The final object is now stored in the variable 'result'

cq.exporters.export(result, OUTPUT_STL)
