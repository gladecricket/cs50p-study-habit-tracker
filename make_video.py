from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg, subprocess, os
slides=[("Study Habit Tracker",["Zihan Wang","GitHub: gladecricket","edX: lloydxxx","Shijiazhuang, China","December 27, 2026","CS50P Final Project"])]
slides+=[("What it does",["Log study sessions from the command line","Sessions are stored in a plain CSV file","Review sessions and see totals, streaks,","and a per-subject breakdown"])]
slides+=[("Demo: add and list",["$ python project.py add Python 60 --date 2026-12-25","Added 60 minutes of Python on 2026-12-25","$ python project.py add Math 30 --date 2026-12-26","Added 30 minutes of Math on 2026-12-26","$ python project.py add Python 45 --note regex","Added 45 minutes of Python","$ python project.py list","2026-12-25  Python: 60 min","2026-12-26  Math: 30 min","2026-12-27  Python: 45 min (regex)"])]
slides+=[("Demo: stats",["$ python project.py stats","Sessions: 3","Total: 135 minutes","Current streak: 3 day(s)","By subject:","  Python: 105 minutes","  Math: 30 minutes"])]
slides+=[("Design and tests",["project.py: main, load_sessions, save_sessions,","add_session, total_minutes, summarize_by_subject,","current_streak, format_stats","Validation: subject, positive minutes, ISO date","test_project.py: 6 pytest tests, all passing","Only the Python standard library is used","","Thank you!"])]
def font(size,bold=False):
    name="DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ["/usr/share/fonts/truetype/dejavu/","/usr/share/fonts/"]:
        p=base+name
        if os.path.exists(p):
            return ImageFont.truetype(p,size)
    return ImageFont.load_default()
os.makedirs("/tmp/slides",exist_ok=True)
for i,(title,lines) in enumerate(slides):
    img=Image.new("RGB",(1280,720),(18,24,38))
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,1280,14],fill=(165,28,48))
    d.text((70,60),title,font=font(54,True),fill=(255,255,255))
    y=170
    for line in lines:
        d.text((70,y),line,font=font(34),fill=(220,228,240))
        y+=52
    img.save(f"/tmp/slides/{i}.png")
with open("/tmp/slides/list.txt","w") as f:
    for i in range(len(slides)):
        f.write(f"file '{i}.png'\nduration 12\n")
    f.write(f"file '{len(slides)-1}.png'\n")
exe=imageio_ffmpeg.get_ffmpeg_exe()
subprocess.run([exe,"-y","-f","concat","-safe","0","-i","/tmp/slides/list.txt","-f","lavfi","-i","anullsrc=channel_layout=stereo:sample_rate=44100","-shortest","-vf","fps=30,format=yuv420p","-c:v","libx264","-c:a","aac","study_habit_tracker.mp4"],check=True)
print("VIDEO_DONE",os.path.getsize("study_habit_tracker.mp4"))
