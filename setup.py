from setuptools import setup
import os
from glob import glob

package_name = 'miniproject_2_fleet_monitor'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='lagab-maria',
    maintainer_email='marialagab2174@gmail.com',
    description='Fleet Monitor Project',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'robot_simulator = miniproject_2_fleet_monitor.robot_simulator:main',
        ],
    },
)
