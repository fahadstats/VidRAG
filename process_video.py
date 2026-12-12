import os
import subprocess

files = os.listdir('videos')
print(files)

for i, file in enumerate(files, start = 1):
    #print(file)
    tutorial_name = file.split(".")[0]
    print(f"{i}. {tutorial_name}")
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{i}. {tutorial_name}.mp3"])
    