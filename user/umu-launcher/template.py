pkgname = "umu-launcher"
pkgver = "1.4.4"
pkgrel = 0
build_style = "configure"
configure_script = "configure.sh"
configure_args = [
    "--prefix=/usr",
    "--use-system-pyzstd",
    "--use-system-urllib",
]
hostmakedepends = [
    "bash",
    "cargo-auditable",
    "python-build",
    "python-hatchling",
    "python-installer",
    "python-setuptools",
    "scdoc",
]
depends = [
    "python-urllib3",
    "python-zstandard",
]
pkgdesc = "Windows game launcher"
license = "GPL-3.0-only"
url = "https://github.com/Open-Wine-Components/umu-launcher"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "19767e226b0b937b1dcdcd00282eb31d1a7bb42ee01d54f6dae78e44ab8e3284"
# no testsuite
options = ["!check"]


def prepare(self):
    from cbuild.util import cargo

    cargo.Cargo(self).vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.make_env.update(renv)
