pkgname = "pegtl"
pkgver = "3.2.9"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DPEGTL_BUILD_EXAMPLES=OFF"]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
pkgdesc = "Parsing Expression Grammar Template Library"
license = "MIT"
url = "https://github.com/taocpp/PEGTL"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "346aeb9644ce976fde499069403983d25e7b701914c6fac87c021cf04911627d"
# int: fails pegtl-test-deprecated_integer
hardening = ["!int"]

if self.profile.cross:
    self.configure_args += ["-DPEGTL_BUILD_TESTS=OFF"]


def post_install(self):
    self.install_license("LICENSE")
