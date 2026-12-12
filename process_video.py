import os
import subprocess

files = os.listdir('Videos')
print(files)

for i, file in enumerate(files, start = 1):
    #print(file)
    tutorial_name = file.split(".")[0]
    print(f"{i}. {tutorial_name}")
    subprocess.run(["ffmpeg", "-i", f"Videos/{file}", f"Audios/{i}. {tutorial_name}.mp3"])
    