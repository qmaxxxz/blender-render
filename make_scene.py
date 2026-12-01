import bpy

# Bersihkan scene bawaan
bpy.ops.wm.read_factory_settings(use_empty=True)

# 1. Tambahkan Kubus
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
cube = bpy.context.active_object

# Animasi kubus berputar (Frame 1 sampai 30)
cube.rotation_euler[2] = 0
cube.keyframe_insert(data_path="rotation_euler", index=2, frame=1)
cube.rotation_euler[2] = 6.28 # 360 derajat dalam radian
cube.keyframe_insert(data_path="rotation_euler", index=2, frame=30)

# 2. Tambahkan Kamera
bpy.ops.object.camera_add(location=(7, -7, 5))
camera = bpy.context.active_object
camera.rotation_euler[0] = 1.1 
camera.rotation_euler[2] = 0.785
bpy.context.scene.camera = camera

# 3. Tambahkan Lampu
bpy.ops.object.light_add(type='SUN', location=(5, 5, 5))

# Simpan sebagai scene.blend
# Simpan sebagai scene.blend di folder volume
bpy.ops.wm.save_as_mainfile(filepath="/volume/scene.blend")
print("✅ scene.blend berhasil dibuat!")
