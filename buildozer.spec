[app]
title = Haneen Ibrahim
package.name = haneen
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 2.0
icon.filename = IMG-20261225-WA9470.jpg
requirements = python3,kivy
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
