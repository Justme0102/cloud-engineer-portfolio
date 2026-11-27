print ("monitor is online")

import psutil
import datetime
import time

time01 = datetime.datetime.now().strftime("%Y-%M-%D %H:%M:%S")

cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent



def monitor_server(cpu,ram,disk):



    if cpu <= 70: 
        print ("normal")

    elif cpu >= 90: 
        print("super hot")

    else:
        print("hot")

        
        

    if ram <= 70: 
            print ("normal")
    
    elif ram >= 90: 
            print("super hot")
    
    else:
            print("hot")


    if disk <= 70: 
            print ("normal")
    
    elif disk >= 90: 
            print("super hot")
    
    else:
            print("hot")


report = (f"""======== SERVER IS RUNNING ========
The status today {time01}  
cpu is %:{cpu}
ram is %:{ram}
disk is%:{disk}""")
    
monitor_server(cpu,ram,disk)

print (report)

with open ("report.txt","a") as file:
      file.write(report)
      file.write("/N")









