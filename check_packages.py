from argostranslate import package

installed = package.get_installed_packages()
print(f"Found {len(installed)} installed package(s):\n")

for pkg in installed:
    print(f"  {pkg.from_code} -> {pkg.to_code}  (path: {pkg.package_path})")
