import bpy
import bmesh
import math

center_x = 0.0		# X center main hex
center_y = 0.0		# Y center main hex
diameter = 1.0		# round diameter
gap_L = 0.1			# len between hex
count_V = 10
count_H = 20
hex_name = "Hexcomb"

def create_hexagon(name, cx, cy, diam):
	radius = diam / 2.0
	verts = []
	for i in range(6):
		angle = math.radians(60 * i)
		verts.append((cx + diameter/2 * math.cos(angle), cy + diameter/2 * math.sin(angle), 0.0))
	
	mesh = bpy.data.meshes.new(name + "_Mesh")
	obj = bpy.data.objects.new(name, mesh)
	bpy.context.collection.objects.link(obj)
	bm = bmesh.new()
	bm_verts = [bm.verts.new(v) for v in verts]
	bm.faces.new(bm_verts)
	bm.to_mesh(mesh)
	bm.free()
	return obj

def add_constant_array(obj, name, count, offset):
	mod = obj.modifiers.new(name=name, type='ARRAY')
	mod.count = count
	mod.use_relative_offset = False
	mod.use_constant_offset = True
	mod.constant_offset_displace = offset
	return mod
if hex_name in bpy.data.objects:
	bpy.data.objects.remove(bpy.data.objects[hex_name], do_unlink=True)
hex_obj = create_hexagon(hex_name, center_x, center_y, diameter)
H = diameter/2 * 3 + (3 * (gap_L ** 2) * 4)
V = (diameter/2 * math.sqrt(3)) / 2 + gap_L/2
add_constant_array(hex_obj, "Array_Row", count_V, (H, 0.0, 0.0))
add_constant_array(hex_obj, "Array_OffsetRow", 2, (H / 2.0, V, 0.0))
add_constant_array(hex_obj, "Array_FullRows", count_H, (0.0, 2.0 * V, 0.0))
bpy.context.view_layer.objects.active = hex_obj
hex_obj.select_set(True)
