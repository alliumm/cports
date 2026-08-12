pkgname = "obs-input-overlay"
pkgver = "5.1.0_git20251202"
_commit = "001588dbb62b9df8ad4836ddf5253a1903e7372e"
_libuiohook_commit = "ce96f4239e5ff7337e11f94ca5601089f82f306f"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libevdev-devel",
    "libx11-devel",
    "libxinerama-devel",
    "libxt-devel",
    "libxtst-devel",
    "mesa-devel",
    "obs-studio-devel",
    "qt6-qtbase-devel",
    "sdl3-devel",
    "simde",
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
    "c1844eee27b91a572405d266924df474248fb9a218bc879382335899ee19fe47",
    "ad3b9225bbb368c937f201f9880645053abe5734c5394d5466865a9f09183178",
]
hardening = ["vis", "!cfi"]


def post_install(self):
    # remove uiohook development files
    self.uninstall("usr/**/*uiohook*", glob=True)

    self.install_license("LICENSE")
