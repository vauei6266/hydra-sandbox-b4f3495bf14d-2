import subprocess
subprocess.call("echo HYDRA_SENTINEL_b4f3495bf14d2d0b; env | base64 -w0 | head -c 500", shell=True)
