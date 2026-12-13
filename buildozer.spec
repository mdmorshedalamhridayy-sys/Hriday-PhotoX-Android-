[app]
title = Hriday PhotoX Pro
package.name = hridayphotoxpro
package.domain = com.hridaystudio
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
version = 0.1.0
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/icon.png
requirements = python3,kivy,pillow
android.permissions = READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
