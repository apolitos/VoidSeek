from setuptools import setup

setup(
    name='voidseek',
    version='1.0',
    py_modules=['terminal'],
    install_requires=[
        'colorama',
        'psutil',
        'SpeechRecognition',
        'pyaudio'
    ],
    entry_points={
        'console_scripts': [
            'voidseek=terminal:main',
        ],
    },
)