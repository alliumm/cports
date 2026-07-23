pkgname = "xr-hardware-udev"
pkgver = "1.1.1_git20260501"
pkgrel = 0
_commit = "5a01321f274bbe67d7ab0c154fd9ea40e4d763be"
pkgdesc = "Udev rules XR devices"
license = "BSL-1.0"
url = "https://gitlab.freedesktop.org/monado/utilities/xr-hardware"
source = f"{url}/-/archive/{_commit}/xr-hardware-{_commit}.tar.gz"
sha256 = "7ae74dab816a6fdd9a28ba045eeb73f919a43e2e380edf0528877edcb316b937"


def install(self):
    self.install_license("LICENSE.txt")
    self.install_file("*.hwdb", "usr/lib/udev/hwdb.d", glob=True)
    self.install_file("*.rules", "usr/lib/udev/rules.d", glob=True)
