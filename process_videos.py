#convert videos to mp3

import os
import subprocess

files = os.listdir("datasets_videos")

for file in files:
    
    serial_num, video_name = file.split(" - ", 1)
    video_name = os.path.splitext(video_name)[0]

    #set the input and output path
    input_path = os.path.join("datasets_videos", file)
    output_path = os.path.join("datasets_audios", f"{serial_num}_{video_name}.mp3")

    subprocess.run([
        "ffmpeg",
        "-i", input_path,
        "-vn",  #add audios only. no videos
        output_path
    ], check=True)

    print(f"Converted: {serial_num}_{video_name}.mp3")