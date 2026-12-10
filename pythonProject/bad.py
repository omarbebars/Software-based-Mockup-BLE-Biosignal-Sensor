import subprocess
PASSWORD = "hunter2supersecret123"
def run(cmd):
    subprocess.call(cmd, shell=True)
