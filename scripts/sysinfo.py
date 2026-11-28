import os
import platform
import sys

print("Python version :", sys.version.split()[0])
print("OS             :", platform.system(), platform.release())
print("Machine        :", platform.machine())
print("Hostname       :", platform.node())
print("Working dir    :", os.getcwd())
print("CPU cores      :", os.cpu_count())
