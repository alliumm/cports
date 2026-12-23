pkgname = "steam-devices-udev"
pkgver = "1.0.0.61_git20260625"
pkgrel = 0
_commit = "22ec85e5ff5ea2e15c56d71a41bcbef46356cd60"
pkgdesc = "Udev rules for use with the Steam flatpak"
license = "MIT"
url = "https://github.com/ValveSoftware/steam-devices"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "ca8d13d1ad744c495a10be95ab75deff27045208c5e22d799642863c1a65d0a1"


def install(self):
    self.install_license("LICENSE")
    self.install_file("*.rules", "usr/lib/udev/rules.d", glob=True)
