OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_040.stl"

import cadquery as cq

# Define dimensions
body_diameter = 20
body_length = 50
mouthpiece_diameter_start = 10
mouthpiece_diameter_end = 4
mouthpiece_length = 20

# Create the cylindrical body of the whistle
whistle_body = (
    cq.Workplane("XY")
    .circle(body_diameter / 2)
    .extrude(body_length)
)

# Create the conical mouthpiece of the whistle
def cone_profile(t):
    return (mouthpiece_diameter_start - t * (mouthpiece_diameter_start - mouthpiece_diameter_end) / mouthpiece_length) / 2

mouthpiece = (
    cq.Workplane("XY")
    .circle(mouthpiece_diameter_start / 2)
    .workplane(offset=body_length)
    .sweep(
        cq.Sketch()
        .polyline([(0, 0), (mouthpiece_length, 0)])
        .close(),
        path=cq.Edge.makeLine((0, 0, 0), (0, 0, mouthpiece_length)),
        profile=cone_profile
    )
)

# Combine the body and the mouthpiece
result = whistle_body.union(mouthpiece)

# The result is now ready to be exported as an STL file externally

cq.exporters.export(result, OUTPUT_STL)
