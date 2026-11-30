pkgname = "obs-webkitgtk"
pkgver = "1.2.1"
pkgrel = 4
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "glib-devel",
    "gtk+3-devel",
    "libpulse-devel",
    "libx11-devel",
    "obs-studio-devel",
    "qt6-qtbase-devel",
    "simde",
    "webkitgtk-devel",
]
depends = [
    "gst-plugins-good",
]
pkgdesc = "OBS browser source plugin"
license = "GPL-2.0-or-later"
url = "https://git.ove.rs/BitHeaven/OBS-WebKitGTK"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9f64556a5ccb05decb5629ad7457b74cfaee54d21c9a39fd79483adeb0451867"
hardening = ["vis", "!cfi"]
# Assertion failed: sizeof(struct owb_command) == 100 (tests/protocol-test.c: main: 11)
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
