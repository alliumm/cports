pkgname = "lix"
pkgver = "2.96.0_git20261208"
pkgrel = 0
_commit = "c958d3cca954ceb58c9023ae4a0bda1a25548f71"
build_style = "meson"
configure_args = [
    "-Dprofile-dir=/usr/lib/profile.d",
    # tests are skipped
    "-Denable-tests=false",
]
hostmakedepends = [
    "bash",
    "busybox-static-bin",
    "cargo-auditable",
    "cbindgen",
    "cmake",
    "doxygen",
    "jq",
    "lsof",
    "mdbook",
    "meson",
    "pkgconf",
    "python",
]
makedepends = [
    "boost-devel",
    "brotli-devel",
    "capnproto-devel",
    "curl-devel",
    "dinit-chimera",
    "gc-devel",
    "libarchive-devel",
    "libseccomp-devel",
    "libsodium-devel",
    "lowdown-devel",
    "nlohmann-json",
    "openssl3-devel",
    "pegtl",
    "python-frontmatter",
    "python-pycapnp",
    "python-pyyaml",
    "sqlite-devel",
]
depends = [
    "busybox-static-bin",
]
pkgdesc = "Purely functional package manager"
license = "LGPL-2.1-or-later"
url = "https://git.lix.systems/lix-project/lix"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "0c14b9af3ce2fa158be88d9637b95ecd8b25e37b03a42a8de2124587b5ce61b6"
# tests require rapidcheck
options = ["!check"]


def post_patch(self):
    from cbuild.util import cargo

    cargo.Cargo(self, wrksrc=".").vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.env.update(renv)


def post_install(self):
    self.uninstall("usr/lib/systemd")
    # don't package html docs
    self.uninstall("usr/share/doc")

    self.install_file(self.files_path / "nix.conf", "usr/share/nix")
    self.install_service(self.files_path / "nix-daemon")
    self.install_sysusers(self.files_path / "sysusers.conf", "nix-daemon")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf", "nix")


@split("devel")
def _(self):
    return self.default_devel()
