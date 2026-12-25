pkgname = "bpf-linker"
pkgver = "0.13.0"
# must match the version used by rust
_llvm_majver = 23
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [f"llvm{_llvm_majver}-devel"]
checkdepends = ["rust-bpf"]
pkgdesc = "BPF static linker"
license = "Apache-2.0"
url = "https://github.com/aya-rs/bpf-linker"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "c2d0cdd32b6566301b93a8a8c44030330c2fdce85edc0ee3e6c5bef35f2a2186"
env = {"LLVM_PREFIX": f"/usr/lib/llvm{_llvm_majver}"}
