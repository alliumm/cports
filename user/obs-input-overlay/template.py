pkgname = "obs-input-overlay"
pkgver = "5.1.3_git20261110"
_commit = "7d97ae9e66d9e4dd968f759fcafd447969510f23"
_libuiohook_commit = "98b8c0bb536c9987989c6363493bb4b5da6e9ba7"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "extra-cmake-modules",
    "libevdev-devel",
    "libglvnd-devel",
    "libx11-devel",
    "libxinerama-devel",
    "libxt-devel",
    "libxtst-devel",
    "obs-studio-devel",
    "qt6-qtbase-devel",
    "sdl3-devel",
    "simde",
    "wayland-protocols",
]
pkgdesc = "OBS plugin for input display"
license = "GPL-2.0-only"
url = "https://obsproject.com/forum/threads/input-overlay.72759"
source = [
    f"https://github.com/univrsal/input-overlay/archive/{_commit}.tar.gz",
    f"https://github.com/TolikPylypchuk/libuiohook/archive/{_libuiohook_commit}.tar.gz",
]
source_paths = [
    ".",
    "deps/libuiohook",
]
sha256 = [
    "89d2ea176c8416e524cdb09051d91f71f607b0f08ffd54d33bd7bd4334f4daad",
    "6fa362312cd363fb6d2c54d240ca495466ae2150ea3af5b97d1f5bec3ed890ef",
]
hardening = ["vis", "!cfi"]


def post_install(self):
    self.install_license("LICENSE")
