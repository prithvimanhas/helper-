import argostranslate.package

argostranslate.package.update_package_index()
available = argostranslate.package.get_available_packages()

de_pkg = next(p for p in available if p.from_code ==
              "en" and p.to_code == "de")
ja_pkg = next(p for p in available if p.from_code ==
              "en" and p.to_code == "ja")

argostranslate.package.install_from_path(de_pkg.download())
argostranslate.package.install_from_path(ja_pkg.download())

print("Done — packages installed.")
