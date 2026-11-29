pkgname = "ddcutil"
pkgver = "3.0.2"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
]
makedepends = [
    "acl-devel",
    "dbus-devel",
    "glib-devel",
    "jansson-devel",
    "kmod-devel",
    "libdrm-devel",
    "libusb-devel",
    "libx11-devel",
    "libxext-devel",
    "libxrandr-devel",
    "linux-headers",
    "udev-devel",
]
pkgdesc = "Control monitor settings using DDC/CI and USB"
license = "GPL-2.0-or-later"
url = "https://www.ddcutil.com"
source = (
    f"https://github.com/rockowitz/ddcutil/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "d6b2a42378233aaff6188a0a5ff9fa0e959cb95742367e2cdfa2c6a023c7fe26"
# breaks symbols
hardening = ["!vis"]
# no tests
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
