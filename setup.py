from setuptools import find_packages, setup

package_name = 'gas_system'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='safa',
    maintainer_email='safa@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'sensor = gas_system.gas_sensor_node:main',
            'processing = gas_system.gas_processing_node:main',
            'alarm = gas_system.alarm_node:main',
        ],
    },
)
