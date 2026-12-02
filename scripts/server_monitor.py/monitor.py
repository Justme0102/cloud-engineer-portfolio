import psutil
from datetime import datetime

cpu = psutil.cpu_percent(interval=1)
ram =psutil.virtual_memory().percent
disk =psutil.disk_usage("/").percent
time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
server = (cpu,
          ram,
          disk)

def status(x, y, z):


    if cpu >= 85:
        print ("the cpu is hot")
    elif cpu <= 65:
        print ("the cpu is coold")
    else: 
        print ("the cpu is normal")

    if ram >= 85:
        print ("the ram is hot")
    elif ram <= 65:
        print ("the ram is coold")
    else: 
        print ("the ram normal")

    if disk >= 85:
        print("the disk is hot")
    elif disk <= 65:
        print("the disk is coold")
    else: 
        print ("the disk is normal")


with open("server.log", "a") as file:
    file.write(
        f"{time} | CPU: {cpu}% | RAM: {ram}% | DISK: {disk}%\n"
    )

print("Monitoring information saved successfully!")


print (f"""====The server is online====
today is {time}""")

status(cpu, ram,disk)






