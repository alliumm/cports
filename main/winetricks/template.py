pkgname = "winetricks"
pkgver = "20260125_git20260827"
pkgrel = 0
_commit = "f3890f670867b5ffbc3938726db45c0f7d16c8ba"
build_style = "makefile"
depends = [
    "cmd:7z!7zip",
    "cmd:ar!llvm-binutils",
    "cmd:cabextract!cabextract",
    "cmd:curl!curl",
    "cmd:sha256sum!chimerautils",
    "cmd:unzip!unzip",
    "cmd:wine!wine",
    "cmd:xdg-open!xdg-utils",
    "cmd:xz!xz",
    "cmd:zenity!zenity",
]
pkgdesc = "Helper script for Wine"
license = "LGPL-2.1-or-later"
url = "https://github.com/Winetricks/winetricks"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "69e82e4da8937e26ed95c48ed724afacad1bfd0069a8800f757665e9d091e261"
# check: requires connection
options = ["!check"]
