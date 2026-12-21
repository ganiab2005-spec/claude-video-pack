# Volumetric cumulus row, rendered with Cycles on a transparent background (lit by a sun from above + blue sky ambient).
# usage: Blender -b -P clouds.py -- out.png W H seed [samples]
import bpy, sys, math

argv = sys.argv[sys.argv.index("--") + 1:]
out, W, H, seed = argv[0], int(argv[1]), int(argv[2]), float(argv[3])
samples = int(argv[4]) if len(argv) > 4 else 64
camz = float(argv[5]) if len(argv) > 5 else -0.2
pitch = float(argv[6]) if len(argv) > 6 else 90.5
camy = float(argv[7]) if len(argv) > 7 else -22

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
import os
try:
    if os.environ.get("CYCLES_CPU"): raise RuntimeError("cpu requested")
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    sc.cycles.device = "GPU"
except Exception as e:
    print("GPU fallback", e)
sc.cycles.samples = samples
sc.cycles.use_denoising = True
sc.cycles.volume_step_rate = 2.0
sc.cycles.max_bounces = 32
sc.cycles.volume_bounces = 24
sc.cycles.transparent_max_bounces = 16
sc.cycles.volume_max_steps = 256
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"

# world: blue sky light (gives the blue-grey undersides)
world = bpy.data.worlds.new("sky"); sc.world = world
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value = (0.25, 0.45, 1.0, 1)
bg.inputs[1].default_value = 0.9

# sun from above, slightly in front
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(12), math.radians(-8), 0))
sun = bpy.context.object; sun.data.energy = 6.0; sun.data.angle = math.radians(8)
sun.data.color = (1.0, 0.98, 0.95)

# cloud row: long box along X
SX, SY, SZ = 14.0, 2.6, 2.6
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
box = bpy.context.object; box.scale = (SX, SY, SZ)
mat = bpy.data.materials.new("cloud"); mat.use_nodes = True
nt = mat.node_tree; N = nt.nodes; L = nt.links
for n in list(N):
    N.remove(n)
outn = N.new("ShaderNodeOutputMaterial")
vol = N.new("ShaderNodeVolumePrincipled")
vol.inputs["Color"].default_value = (1, 1, 1, 1)
vol.inputs["Anisotropy"].default_value = 0.35
L.new(vol.outputs[0], outn.inputs["Volume"])

tc = N.new("ShaderNodeTexCoord")
mul = N.new("ShaderNodeVectorMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = (SX, SY, SZ)
L.new(tc.outputs["Object"], mul.inputs[0])
sep = N.new("ShaderNodeSeparateXYZ"); L.new(mul.outputs[0], sep.inputs[0])

def math_node(op, a=None, b=None):
    m = N.new("ShaderNodeMath"); m.operation = op
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: L.new(v, m.inputs[i])
    return m.outputs[0]

# big wave along x: shifts the row up/down (wavy band)
wave = N.new("ShaderNodeTexNoise"); wave.noise_dimensions = "1D"
wave.inputs["Scale"].default_value = 0.09; wave.inputs["Detail"].default_value = 1.0
L.new(sep.outputs["X"], wave.inputs["W"])
wave_off = math_node("MULTIPLY", math_node("SUBTRACT", wave.outputs[0], 0.5), 3.2)
z = math_node("SUBTRACT", sep.outputs["Z"], wave_off)

# billow noise (3D, seeded by W)
bil = N.new("ShaderNodeTexNoise"); bil.noise_dimensions = "4D"
bil.inputs["W"].default_value = seed
bil.inputs["Scale"].default_value = 0.42; bil.inputs["Detail"].default_value = 6.0
bil.inputs["Roughness"].default_value = 0.55
L.new(mul.outputs[0], bil.inputs["Vector"])
fine = N.new("ShaderNodeTexNoise"); fine.noise_dimensions = "4D"
fine.inputs["W"].default_value = seed * 1.7 + 3
fine.inputs["Scale"].default_value = 1.6; fine.inputs["Detail"].default_value = 4.0
L.new(mul.outputs[0], fine.inputs["Vector"])

# ellipse radius in (y, z): flatter bottom
ry, rz = 1.9, 1.5
yy = math_node("DIVIDE", sep.outputs["Y"], ry)
zz = math_node("DIVIDE", z, rz)
r = math_node("SQRT", math_node("ADD", math_node("MULTIPLY", yy, yy), math_node("MULTIPLY", zz, zz)))
d = math_node("SUBTRACT", 1.0, r)
d = math_node("ADD", d, math_node("MULTIPLY", math_node("SUBTRACT", bil.outputs[0], 0.5), 1.6))
d = math_node("ADD", d, math_node("MULTIPLY", math_node("SUBTRACT", fine.outputs[0], 0.5), 0.35))
# flatten the base a little
base = math_node("MULTIPLY", math_node("ADD", z, 1.3), 1.6)
base = N.new("ShaderNodeClamp"); L.new(math_node("MULTIPLY", math_node("ADD", z, 1.35), 1.4), base.inputs[0])
d = math_node("MULTIPLY", d, base.outputs[0])
mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.0; mr.inputs[2].default_value = 0.22
mr.inputs[3].default_value = 0.0; mr.inputs[4].default_value = 20.0
L.new(d, mr.inputs[0])
L.new(mr.outputs[0], vol.inputs["Density"])
box.data.materials.append(mat)

# camera looking at the row from the side (slightly below its middle)
bpy.ops.object.camera_add(location=(0, camy, camz), rotation=(math.radians(pitch), 0, 0))
cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50
cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 36
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
