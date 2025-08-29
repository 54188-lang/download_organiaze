import os
dir_path = "C:\softwaredownload"
dir_path_new = "C:\download_settle"
def check_files(entry):
    if entry not in os.listdir(os.path.join(dir_path_new, entry.split('.')[-1])):
        return True
def read_write():
    entries = os.listdir(dir_path)
    for entry in entries:
        path = os.path.join(dir_path, entry)
        if check_files(entry):
            new_path = os.path.join(dir_path_new,entry.split('.')[-1],entry)
            os.makedirs(os.path.join(dir_path_new, entry.split('.')[-1]), exist_ok=True)
            with open(path,'rb') as f:
                info = f.read()
                with open(new_path,'wb') as fn:
                    fn.write(info)
        else:
            continue
        os.remove(path)
if __name__ == '__main__':
    read_write()
