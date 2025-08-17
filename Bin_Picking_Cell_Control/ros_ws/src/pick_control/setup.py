from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'pick_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='radwa',
    maintainer_email='radwaelsobki@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'door_node = pick_control.door_node:main',
            'scanner_node = pick_control.scanner_node:main',
            'ebutton_node = pick_control.ebutton_node:main',
            'stacklight_node = pick_control.stacklight_node:main'
            # 'ros2_api_node = pick_control.ros2_api_node:main'
        ],
    },
)
