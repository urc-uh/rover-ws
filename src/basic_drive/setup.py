from setuptools import find_packages, setup
import os
from glob import glob

package_name = "basic_drive"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    package_data={"": ["py.typed"]},
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Violet",
    maintainer_email="jade.topaz@proton.me",
    description="Barebones drivetrain control node for the initial drivetrain build",
    license="GPL-3.0-only",
    extras_require={"test": []},
    entry_points={"console_scripts": []},
)
