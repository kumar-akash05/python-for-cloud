
import os
import datetime
##print(os.system('systeminfo'))  
#print(os.system('free -h'))  
#print(os.system('date'))
#
# def run_command(commnd):
#     return os.system(commnd)
# run_command("date")

def show_Date():
    return datetime.datetime.today()
time=show_Date()

print(time)