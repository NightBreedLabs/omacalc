# Install Omacalc on Fedora or Bazzite

## Fedora RPM

- If you already have an Omacalc RPM built for your Fedora release and architecture, install it with `sudo dnf install ./omacalc-VERSION-RELEASE.ARCH.rpm`, substituting your RPM filename.
- To build the RPM yourself, open Bash in the root of this checkout and install the build tools and dependencies.

  ```bash
  sudo dnf install rpm-build cmake desktop-file-utils gcc-c++ git make \
    qt6-qtbase-devel qt6-qtdeclarative-devel
  ```

- Make a source archive from the `v0.4.2` tag, then build and install the RPM. The spec builds the app and runs the Qt tests offscreen.

  ```bash
  rpm_tree=$(mktemp -d "$HOME/omacalc-rpmbuild.XXXXXX")
  mkdir -p "$rpm_tree/SOURCES"
  git archive --format=tar.gz --prefix=omacalc-0.4.2/ \
    --output="$rpm_tree/SOURCES/omacalc-0.4.2.tar.gz" v0.4.2
  rpmbuild -bb --define "_topdir $rpm_tree" packaging/fedora/omacalc.spec
  sudo dnf install "$rpm_tree/RPMS/$(rpm --eval '%{_arch}')"/omacalc-[0-9]*.rpm
  ```

- Launch **Calculator** from the application menu or run `omacalc`. For desktop theme settings, use `xdg-desktop-portal` with your desktop's backend, such as `xdg-desktop-portal-kde` on KDE Plasma or `xdg-desktop-portal-gnome` on GNOME.
- Remove the Fedora package with `sudo dnf remove omacalc`.

## Bazzite with Fedora Distrobox

- Keep the checkout under your home directory so it is visible inside Distrobox. From Bazzite, create a Fedora box matching the host's Fedora release, then enter it. [Bazzite Distrobox documentation](https://docs.bazzite.gg/Installing_and_Managing_Software/Distrobox/)

  ```bash
  . /etc/os-release
  distrobox create --name omacalc-fedora --image "registry.fedoraproject.org/fedora:$VERSION_ID"
  distrobox enter omacalc-fedora
  ```

- Inside the box, go to the checkout and follow the Fedora RPM steps. Export the launcher from inside the box.

  ```bash
  distrobox-export --app /usr/share/applications/omacalc.desktop
  ```

- Open **Calculator (on omacalc-fedora)** from Bazzite's application menu or run `distrobox enter omacalc-fedora -- omacalc` from the host.
- To remove it, run `distrobox-export --delete --app /usr/share/applications/omacalc.desktop` and `sudo dnf remove omacalc` inside the box.

## Bazzite local install under `~/.local`

- This option runs Omacalc directly on the host. It needs compatible Qt 6 GUI and Qt Declarative runtime libraries on Bazzite. If those are unavailable, use the Distrobox install above.
- In the matching Fedora box, open the checkout and install the build dependencies listed under **Fedora RPM**. Build and test the app inside the box. Copy the executable, launcher, icon, and licenses to your shared home directory.

  ```bash
  cmake -S . -B build/fedora-local -DCMAKE_BUILD_TYPE=Release
  cmake --build build/fedora-local --parallel
  ctest --test-dir build/fedora-local --output-on-failure

  install -Dm755 build/fedora-local/omacalc "$HOME/.local/bin/omacalc"
  desktop-file-install --dir="${XDG_DATA_HOME:-$HOME/.local/share}/applications" \
    --set-key=Exec --set-value="\"$HOME/.local/bin/omacalc\"" pkgbuild/omacalc.desktop
  install -Dm644 pkgbuild/omacalc.svg \
    "${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/scalable/apps/omacalc.svg"
  install -Dm644 -t "$HOME/.local/share/licenses/omacalc" LICENSE fonts/OFL.txt
  ```

- Run `~/.local/bin/omacalc` on Bazzite to verify that the host can load the app and its Qt modules. Then open **Calculator** from the application menu. If the host reports missing libraries or QML modules, use the exported Distrobox launcher.
