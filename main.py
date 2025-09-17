import os
shutdown = input("Do you want to shutdown your computer (y/n)? ")
if shutdown == "y":
    os.system("shutdown /s /t 1" )
else:
    print(" Shutdown is not requested ")
