from setuptools import find_packages, setup

package_name = 'TrackA_Task2'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/TrackA_Task2']),
        ('share/TrackA_Task2', ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gauravgupta',
    maintainer_email='gauravgupta221023@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'send_goal = TrackA_Task2.action_client:main',
        ],
    },
)
