import subprocess


result = subprocess.run(["pgrep","-if", "sober"])
print("FPStoaster ready!")
print(result.returncode)

if result.returncode == 0:
    print("roblox detected")
    print("1 = Light")
    print("2 = Medium")
    print("3 = Max")
    optimize = int(input("How much do you want to optimize your game? "))
    if optimize == 1:
        print("You chose Light")
        subprocess.run(["powerprofilesctl", "set", "performance" ])
    elif optimize == 2:
        print("You chose Medium")
    elif optimize == 3:
        print("You chose Max")
    else: 
        print("Choose a valid option you dingus")
else:
    print("roblox not detected")