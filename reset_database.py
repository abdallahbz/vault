import os

p= "C:\\Users\\user\\Documents\\vault-proj\\"
# for root, dirs, files in os.walk(p):
#     print(dirs)

def show_struct(p, prefix=""):
    res = ""
    for e in os.scandir(p):
        if e.is_dir() and not e.name.startswith(".") and e.name != "__pycache__":
            res += prefix + e.name + "\n" + show_struct(e.path, prefix + "\t") + "\n"
        else:
            res += prefix + e.name + "\n"
    return res
            
with open("struct.txt", "w") as f:
    f.write(show_struct(p))