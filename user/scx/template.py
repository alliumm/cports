pkgname = "scx"
pkgver = "1.1.5"
# must match the version used by rust and bpf-linker
_llvm_majver = 23
pkgrel = 0
build_style = "cargo"
make_build_env = {"BPF_CLANG": f"clang-{_llvm_majver}"}
hostmakedepends = [
    "bpf-linker",
    "cargo-auditable",
    f"llvm{_llvm_majver}-clang",
    "pkgconf",
]
makedepends = [
    "dinit-chimera",
    "elfutils-devel",
    "linux-headers",
    "rust-bpf",
    "rust-src",
    "zlib-ng-compat-devel",
]
depends = ["util-linux-mount"]
pkgdesc = "Sched_ext schedulers"
license = "GPL-2.0-only"
url = "https://github.com/sched-ext/scx"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9672727d186629cb5b291a1c48a5f2f16fae9ae127031cc0e7d7658a2b56434a"
# tests fail in cbuild container
options = ["etcfiles", "!check"]


def post_prepare(self):
    # build scripts need to rebuild part of rust-src but cargo doesn't know
    # where to find its dependencies
    self.cp(
        "/usr/lib/rustlib/src/rust/library/vendor",
        ".",
        recursive=True,
    )


def install(self):
    from cbuild.util import cargo

    scheds = [
        "scx_bpfland",
        "scx_cake",
        "scx_chaos",
        "scx_cosmos",
        "scx_eevdf",
        "scx_lavd",
        "scx_layered",
        "scx_mitosis",
        "scx_p2dq",
        "scx_pandemonium",
        "scx_rusty",
    ]
    for sched in scheds:
        self.install_bin(cargo.target_path(self, sched))

    self.install_lib(self.files_path / "scx.wrapper")
    self.install_service(self.files_path / "scx")
