from setuptools import find_packages, setup

package_name = "dw_motion_limits"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="LamVH",
    maintainer_email="dev@example.com",
    description="Speed and acceleration limits for a mobile base.",
    license="MIT",
    tests_require=["pytest"],
)
