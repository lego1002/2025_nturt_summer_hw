from setuptools import setup

package_name = 'virtual_racecar'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/race_sim.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yourname',
    maintainer_email='gdteyuj123@gmail.com',
    description='Virtual racecar simulation in RViz',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'track_publisher = virtual_racecar.track_publisher:main',
            'car_controller = virtual_racecar.car_controller:main',
            'offtrack_detector = virtual_racecar.offtrack_detector:main',
            'penalty_manager = virtual_racecar.penalty_manager:main',
        ],
    },
)

