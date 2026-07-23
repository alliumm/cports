pkgname = "openxr-loader"
pkgver = "1.1.61"
pkgrel = 1
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libx11-devel",
    "libxrandr-devel",
    "libxxf86vm-devel",
    "mesa-devel",
    "vulkan-headers",
    "vulkan-loader-devel",
    "wayland-devel",
]
pkgdesc = "Khronos OpenXR loader"
license = "Apache-2.0"
url = "https://github.com/KhronosGroup/OpenXR-SDK-Source"
source = f"{url}/archive/refs/tags/release-{pkgver}.tar.gz"
sha256 = "b88e83e2515cadb08608747b6c0f272a62b04f5089a965288f3aa4a4332291ba"


def post_install(self):
    self.install_license("LICENSE")


@subpackage("openxr-loader-devel")
def _(self):
    return self.default_devel()
