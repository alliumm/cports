pkgname = "busybox-static-bin"
pkgver = "1.38.0"
pkgrel = 5
build_style = "makefile"
make_build_args = ["SKIP_STRIP=y"]
make_check_args = make_build_args
make_check_env = {
    "SKIP_INTERNET_TESTS": "1",
    "SKIP_KNOWN_BUGS": "1",
}
hostmakedepends = [
    "perl",
]
makedepends = [
    "libatomic-chimera-devel-static",
    "linux-headers",
    "llvm-runtimes-devel-static",
    "musl-devel-static",
]
checkdepends = [
    "zip",
]
provides = [self.with_pkgver("busybox")]
pkgdesc = "Minimal coreutils"
subdesc = "static binary"
license = "GPL-2.0-only"
url = "https://busybox.net"
source = f"{url}/downloads/busybox-{pkgver}.tar.bz2"
sha256 = "34f9ea6ff8636f2c9241153b9114eefa9e65674a45318ae1ef95bb5f31c53bb2"
# lots of failures due to glibc/gnu coreutils assumptions
options = ["!check"]


def configure(self):
    self.cp(self.files_path / "config", ".config")


def install(self):
    self.install_bin("busybox")
    self.install_man("docs/busybox.1")
