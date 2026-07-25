
import pyvista as pv

mesh = pv.read(r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_074/output.stl")
plotter = pv.Plotter(off_screen=True)
plotter.add_mesh(mesh, show_edges=True)
plotter.camera_position = "iso"
plotter.show(screenshot=r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_074/render.png")
