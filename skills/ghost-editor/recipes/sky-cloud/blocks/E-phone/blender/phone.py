# Realistic phone (iPhone-15-Pro-like) floating and turning, rendered as an RGBA PNG sequence.
# Run: Blender -b -P phone.py -- OUTDIR [scale%] [frame_start frame_end] [step]
# Comp time t (s) = reference after_crop time - 65.5 ; frame = round(t*30)+1. Poses fitted by tools/fit_pose2.py.
import bpy, bmesh, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/phone_frames"
SCALE = int(argv[1]) if len(argv) > 1 else 100
FS, FE = (int(argv[2]), int(argv[3])) if len(argv) > 3 else (1, 252)
STEP = int(argv[4]) if len(argv) > 4 else 1
HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.path.join(HERE, "..", "screens")

# ---------- scene reset ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, SCALE
sc.render.fps = 30
sc.frame_start, sc.frame_end, sc.frame_step = FS, FE, STEP
for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try:
        sc.render.engine = eng; break
    except TypeError:
        pass
sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
try:
    sc.eevee.taa_render_samples = 24
except Exception:
    pass
sc.render.use_motion_blur = True
sc.render.motion_blur_shutter = 0.5
try:
    sc.eevee.motion_blur_steps = 4
except Exception:
    pass
sc.render.filepath = os.path.join(OUT, "ph_")

# ---------- dimensions (metres) ----------
W, H, T = 0.0706, 0.1466, 0.00825
R_OUT = 0.0112              # outer corner radius
RIM = 0.0014                # metal visible from the front
BEZ = 0.0013                # black border around the display
SW, SH = W - 2 * (RIM + BEZ), H - 2 * (RIM + BEZ)

def rrect(w, h, r, n=18):
    pts = []
    for cx, cy, a0 in [(w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)]:
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def mesh_obj(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob

def flat_rrect(name, w, h, r, z, flip=False, uv=False, mirror_u=False):
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z)) for x, y in rrect(w, h, r)]
    if flip: vs.reverse()
    f = bm.faces.new(vs)
    if uv:
        lay = bm.loops.layers.uv.new("UVMap")
        for l in f.loops:
            u = l.vert.co.x / w + 0.5
            l[lay].uv = ((1 - u) if mirror_u else u, l.vert.co.y / h + 0.5)
    return mesh_obj(name, bm)

def prism(name, w, h, r, t, bevel):
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, -t/2)) for x, y in rrect(w, h, r)]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    top = [g for g in ext["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=top, vec=(0, 0, t))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(name, bm)
    m = ob.modifiers.new("bev", "BEVEL"); m.width = bevel; m.segments = 8
    m.limit_method = "ANGLE"; m.angle_limit = math.radians(40); m.harden_normals = False
    for p in ob.data.polygons: p.use_smooth = True
    try:
        ob.modifiers.new("smooth", "NODES")  # placeholder no-op if smooth-by-angle unavailable
        ob.modifiers.remove(ob.modifiers["smooth"])
    except Exception:
        pass
    return ob

# ---------- materials ----------
def principled(name, base, metal=0.0, rough=0.3, ior_level=0.5, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = ior_level
    if coat and "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = 0.03
    return m, b

titan, _ = principled("titanium", (0.80, 0.81, 0.83), metal=1.0, rough=0.2)
glass, _ = principled("blackglass", (0.004, 0.004, 0.005), rough=0.05, ior_level=0.6)

def screen_mat(name, img_a, img_b):
    m, b = principled(name, (0, 0, 0), rough=0.06, ior_level=0.35)
    nt = m.node_tree
    ta = nt.nodes.new("ShaderNodeTexImage"); ta.image = bpy.data.images.load(img_a)
    tb = nt.nodes.new("ShaderNodeTexImage"); tb.image = bpy.data.images.load(img_b)
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.name = "swap"
    nt.links.new(ta.outputs["Color"], mix.inputs["A"]); nt.links.new(tb.outputs["Color"], mix.inputs["B"])
    nt.links.new(mix.outputs["Result"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 1.0
    return m, mix

front_mat, front_mix = screen_mat("screen_front", os.path.join(SCR, "scr_blank.png"), os.path.join(SCR, "scr_post.png"))
back_mat, back_mix = screen_mat("screen_back", os.path.join(SCR, "scr_profile.png"), os.path.join(SCR, "scr_link.png"))

# ---------- phone ----------
rig = bpy.data.objects.new("rig", None); sc.collection.objects.link(rig)
rig.rotation_mode = "XYZ"
body = prism("body", W, H, R_OUT, T, 0.0018); body.data.materials.append(titan)
eps = 0.00006
for side, zsign in (("front", 1), ("back", -1)):
    g = flat_rrect("glass_" + side, W - 2 * RIM, H - 2 * RIM, R_OUT - RIM, zsign * (T/2 + eps), flip=zsign < 0)
    g.data.materials.append(glass)
    s = flat_rrect("screen_" + side, SW, SH, R_OUT - RIM - BEZ * 0.6, zsign * (T/2 + 2 * eps), flip=zsign < 0,
                   uv=True, mirror_u=zsign < 0)
    s.data.materials.append(front_mat if zsign > 0 else back_mat)
    for o in (g, s): o.parent = rig
body.parent = rig

def button(name, x, y, length):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); ob = mesh_obj(name, bm)
    ob.scale = (0.0011, length, 0.0034); ob.location = (x, y, 0)
    m = ob.modifiers.new("bev", "BEVEL"); m.width = 0.0004; m.segments = 4
    for p in ob.data.polygons: p.use_smooth = True
    ob.data.materials.append(titan); ob.parent = rig

button("action", -W/2 - 0.0003, H/2 - 0.030, 0.0065)
button("volup", -W/2 - 0.0003, H/2 - 0.045, 0.0105)
button("voldn", -W/2 - 0.0003, H/2 - 0.059, 0.0105)
button("power", W/2 + 0.0003, H/2 - 0.050, 0.0160)

# ---------- camera ----------
F_PX = 869.1
cam_d = bpy.data.cameras.new("cam"); cam_d.sensor_fit = "HORIZONTAL"; cam_d.sensor_width = 36.0
cam_d.lens = F_PX * 36.0 / 1080.0; cam_d.clip_start = 0.005
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.dof.use_dof = True; cam_d.dof.focus_distance = 0.095; cam_d.dof.aperture_fstop = 64

# ---------- world (image up = world +Y; camera looks along -Z) ----------
wd = bpy.data.worlds.new("sky"); sc.world = wd; wd.use_nodes = True
nt = wd.node_tree; bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(tc.outputs["Generated"], sep.inputs[0])
ramp = nt.nodes.new("ShaderNodeValToRGB"); mr = nt.nodes.new("ShaderNodeMapRange")
mr.inputs["From Min"].default_value = -0.6; mr.inputs["From Max"].default_value = 0.8
nt.links.new(sep.outputs["Y"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
cr = ramp.color_ramp
cr.elements[0].position = 0.0; cr.elements[0].color = (0.92, 0.94, 0.98, 1)
cr.elements[1].position = 1.0; cr.elements[1].color = (0.10, 0.22, 0.62, 1)
e = cr.elements.new(0.45); e.color = (0.80, 0.86, 0.95, 1)
# bright lobe to camera-right/front so the right rim reads white, the left rim grey
dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
dot.inputs[1].default_value = (0.75, 0.1, 0.65)
nt.links.new(tc.outputs["Generated"], dot.inputs[0])
pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 6.0
cl = nt.nodes.new("ShaderNodeMath"); cl.operation = "MAXIMUM"; cl.inputs[1].default_value = 0.0
nt.links.new(dot.outputs["Value"], cl.inputs[0]); nt.links.new(cl.outputs[0], pw.inputs[0])
add = nt.nodes.new("ShaderNodeMix"); add.data_type = "RGBA"; add.blend_type = "ADD"
nt.links.new(pw.outputs[0], add.inputs["Factor"]); nt.links.new(ramp.outputs["Color"], add.inputs["A"])
add.inputs["B"].default_value = (1.6, 1.6, 1.6, 1)
nt.links.new(add.outputs["Result"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0

# ---------- animation ----------
def fr(t): return round(t * 30) + 1
CM = 0.01 * 1.03   # v2: fitted size was 3 % large
def key(t, pos, rot, interp="BEZIER"):
    rig.location = Vector(pos) * CM
    rig.rotation_euler = [math.radians(a) for a in rot]
    rig.keyframe_insert("location", frame=fr(t)); rig.keyframe_insert("rotation_euler", frame=fr(t))

def img_pos(cx, cy, z):  # place phone centre at image (cx,cy) px at depth z (cm, negative)
    return ((cx - 540) * (-z) / F_PX, -(cy - 960) * (-z) / F_PX, z)

P667 = ((-0.17, -2.655, -10.4), (-6.17, -9.31, 2.22))
P671 = ((-0.044, -2.771, -9.846), (-5.41, -9.83, 1.94))
P695 = ((0.336, -3.297, -8.764), (-4.89, -9.39, 2.33))
P710 = ((-0.492, -3.1, -8.712), (-8.05, -7.95, 3.65))
P725 = ((0.423, -3.665, -8.353), (0.33, -187.07, 2.0))   # back face shown (profile); rx negated; v2: spin the other way (left edge recedes)
ROT_IN = (-6.0, -8.0, 2.4)
# entrance: rises out of the clouds, grows (expo-out) and comes into focus
key(0.00, img_pos(520, 1240, -26.0), ROT_IN)
key(0.10, img_pos(520, 1232, -23.4), ROT_IN)
key(0.40, img_pos(520, 1215, -18.3), ROT_IN)
key(0.60, img_pos(510, 1196, -14.5), ROT_IN)
key(0.80, img_pos(512, 1188, -12.48), (-6.1, -8.8, 2.3))
key(1.00, img_pos(524, 1184, -11.15), (-6.15, -9.2, 2.25))
key(1.20, *P667)
key(1.60, *P671)
key(2.40, *P671)
key(3.40, *P695)
key(4.60, *P695)
key(5.40, *P710)
key(5.60, *P710)
# flip (y-spin, right edge recedes), profile on the back face
# v2 flip, measured: left edge recedes 71.2-71.45, edge-on ~71.45 (ref frame-blends two phones there), back face settles 71.6-72.5
def fl(t, cx, z, rot): key(t, img_pos(cx, 1269 + (1341 - 1269) * (t - 5.6) / 1.4, z), rot)
key(5.70, (-0.47, -3.10, -8.712), (-8.0, -12.0, 3.6))
fl(5.80, 500, -8.90, (-7.0, -45.0, 3.4))
fl(5.90, 520, -9.60, (-5.0, -66.0, 3.1))     # v3: pushed back + centred so the near edge does not sweep off-frame
fl(6.00, 470, -9.80, (-2.0, -140.0, 2.7))
fl(6.10, 470, -9.20, (-0.5, -168.0, 2.4))
fl(6.20, 492, -8.60, (0.0, -177.0, 2.2))
fl(6.30, 512, -8.45, (0.2, -180.0, 2.1))
fl(6.50, 548, -8.40, (0.3, -184.5, 2.0))
key(7.00, *P725)
key(7.90, *P725)
key(8.40, (0.43, -3.75, -8.38), (0.4, -187.4, 2.1))
for fc in (rig.animation_data.action.fcurves if hasattr(rig.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"; kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"

def key_val(sock_owner, path, t, v):
    setattr(sock_owner, "default_value", v); sock_owner.keyframe_insert("default_value", frame=fr(t))
fm = front_mix.inputs["Factor"]
key_val(fm, None, 0.0, 0.0); key_val(fm, None, 0.95, 0.0); key_val(fm, None, 1.25, 1.0)
bm_ = back_mix.inputs["Factor"]
key_val(bm_, None, 0.0, 0.0); key_val(bm_, None, 6.60, 0.0); key_val(bm_, None, 6.90, 1.0)

# defocus during the entrance: blur_px = 355.5*|d-F|/d / N  (f=29mm, 30px/mm)
dof = cam_d.dof
def key_fstop(t, n): dof.aperture_fstop = n; dof.keyframe_insert("aperture_fstop", frame=fr(t))
for t, d, blur in [(0.0, 0.26, 44), (0.10, 0.234, 40), (0.40, 0.183, 30), (0.60, 0.145, 20), (0.80, 0.125, 11), (1.00, 0.1115, 6.0), (1.20, 0.107, 2.0)]:
    key_fstop(t, max(1.0, 355.5 * abs(d - 0.095) / d / blur))
key_fstop(1.45, 64)

bpy.ops.render.render(animation=True)
