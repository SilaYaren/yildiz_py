from setuptools import setup

setup(
    name='yildiz_py',
    version='0.0.1',
    packages=['yildiz_py'],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/yildiz_py']),
        ('share/yildiz_py', ['package.xml']),
    ],
    entry_points={'console_scripts': ['yildiz_ciz = yildiz_py.yildiz_ciz:main']},
)
