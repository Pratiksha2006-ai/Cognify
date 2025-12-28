import os
folder = "C:/Users/Admin/Desktop/Shweta"

for f in os.listdir(folder):
    if f.endswith(".txt"):
        os.rename(os.path.join(folder, f), os.path.join(folder, "File_" + f))
print("Files renamed successfully!")
