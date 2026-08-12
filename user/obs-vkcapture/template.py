pkgname = "obs-vkcapture"
pkgver = "1.5.6"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libx11-devel",
    "libxcb-devel",
    "mesa-devel",
    "obs-studio-devel",
    "simde",
    "vulkan-loader-devel",
    "wayland-devel",
]
pkgdesc = "OBS plugin for Vulkan/OpenGL game capture"
license = "GPL-2.0-only"
url = "https://github.com/nowrep/obs-vkcapture"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4f0eecd574cf4765bf8a4c5e09b7c764d1c4a9128e6c6fea99e2c6474c494fe0"
hardening = ["vis", "!cfi"]


def post_install(self):
    self.install_license("LICENSE")
