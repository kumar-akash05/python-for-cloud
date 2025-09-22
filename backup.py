import shutil
import datetime
import os

def backup_files(source,destination):
    today = datetime.datetime.today().strftime("%Y%m%d_%H%M%S")
    backup_files_name = os.path.join(destination, f"backup_{today}")
    shutil.make_archive(backup_files_name,'gztar',source)
    print(f"✅ Backup created: {backup_files_name}.tar.gz")
source = r"C:\Users\bipin\OneDrive\Desktop\Python class"
destination = r"C:\Users\bipin\OneDrive\Desktop\Python class\backup"
backup_files(source,destination)
