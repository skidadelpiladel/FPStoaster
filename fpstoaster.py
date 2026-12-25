import subprocess


result = subprocess.run(["pgrep","-if", "sober"])
print("FPStoaster ready!")
print(result.returncode)

if result.returncode == 0:
    print("roblox detected")
else:
    print("roblox not detected")