
[app]

title = Physics Lab
package.name = physicslab
package.domain = org.physicslab

source.dir = .
source.main = main.py
source.include_exts = py

version = 1.0

requirements = hostpython3==3.11.16,python3==3.11.16,cython,pygame-ce

orientation = landscape
fullscreen = 1

android.api = 34
android.minapi = 24
android.ndk_api = 24
android.accept_sdk_license = True
android.archs = arm64-v8a,armeabi-v7a

p4a.url = https://github.com/kivy/python-for-android
p4a.branch = develop
p4a.local_recipes = ./p4a-recipes

[buildozer]

log_level = 2
