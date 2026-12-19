
[app]
title = Calculadora
package.name = calculadora
package.domain = ec.neidelin
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = .git,.github,tests,bin,.buildozer,__pycache__
version = 1.0.0
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/presplash.png

# Android
android.archs = arm64-v8a, armeabi-v7a
android.ndk = 25b
android.minapi = 23
android.api = 33
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.accept_sdk_license = True
android.allow_backup = True
android.gradle_dependencies =

p4a.branch = master

# Buildozer
[buildozer]
log_level = 2
warn_on_root = 1

