from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'ros2_beginner_bot'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        # Required: register the package with ament
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        # Required: install package.xml
        ('share/' + package_name, ['package.xml']),
        # Install all launch files
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='your@email.com',
    description='Beginner ROS2 Jazzy package: telemetry pub/sub + service',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # Format: 'executable_name = package.module:main_function'
            'telemetry_publisher   = ros2_beginner_bot.telemetry_publisher:main',
            'telemetry_subscriber  = ros2_beginner_bot.telemetry_subscriber:main',
            'battery_check_service = ros2_beginner_bot.battery_check_service:main',
        ],
    },
)
