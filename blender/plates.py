"""The welcome box's pictures: each featured dish on a plate, cut out, from the same models the site uses.
blender -b --factory-startup --python plates.py -- <public/models> <out folder>   (then save the PNGs as webp in src/assets/plates)"""
import bpy, sys
from mathutils import Vector

MODELS, OUT = sys.argv[sys.argv.index("--") + 1:][:2]
PICS = {"beans": "frenchbean", "cabbage": "cabbage", "chicken": "friedchicken", "curry": "curry", "sweetsour": "sweetsour", "tofu": "eggtofu", "tomatoegg": "tomatoegg"}
SHINE = {"soft": .7, "egg": .5, "crisp": .9, "thin": .45}


def load(name):
    old = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f"{MODELS}/{name}.glb")
    new = [o for o in bpy.data.objects if o not in old]
    for o in new:
        for slot in o.material_slots if o.type == "MESH" else []:
            m = bpy.data.materials.new("m"); m.use_nodes = True
            b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            b.inputs["Roughness"].default_value = SHINE.get(slot.material.name.split(".")[0], .3)
            a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = o.data.color_attributes[0].name
            m.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"])
            slot.material = m
    return new


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
for o in load("props"):
    if o.name != "plate":
        bpy.data.objects.remove(o)
l = bpy.data.lights.new("sun", "SUN"); l.energy = 2.5; l.angle = .15
sun = bpy.data.objects.new("sun", l); scene.collection.objects.link(sun)
sun.rotation_euler = Vector((6, 7, -13)).to_track_quat("-Z", "Y").to_euler()
w = scene.world = bpy.data.worlds.new("w"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (1, .96, .92, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = .6
cam = scene.camera = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); scene.collection.objects.link(cam)
cam.data.lens = 80
cam.location = (0, -3.5, 3.5)
cam.rotation_euler = (Vector((0, 0, .13)) - cam.location).to_track_quat("-Z", "Y").to_euler()
scene.render.engine = "CYCLES"; scene.cycles.samples = 32; scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"; scene.render.threads = 8
scene.render.film_transparent = True
scene.render.resolution_x, scene.render.resolution_y = 560, 440
scene.view_settings.view_transform = "Standard"
for pic, dish in PICS.items():
    got = load(dish)
    for o in got:
        o.location.z = .062; o.scale = (1.15,) * 3
    scene.render.filepath = f"{OUT}/{pic}.png"
    bpy.ops.render.render(write_still=True)
    for o in got:
        bpy.data.objects.remove(o)
