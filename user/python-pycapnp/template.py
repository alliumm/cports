pkgname = "python-pycapnp"
pkgver = "2.3.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "pkgconf",
    "python-build",
    "python-cython",
    "python-installer",
    "python-pkgconfig",
    "python-setuptools",
    "python-wheel",
]
makedepends = [
    "capnproto-devel",
    "python-devel",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python Cap'n Proto bindings"
license = "BSD-2-Clause"
url = "https://github.com/capnproto/pycapnp"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4dce8ba9a1883807703b6fa239b1f2690d0f2c06cbc00ff147844891133cda43"
# ModuleNotFoundError: No module named 'capnp.lib.capnp'
# don't know how to fix this
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")
