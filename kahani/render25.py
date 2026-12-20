import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache25'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":25,"title":"Sakina: shukr se nayi shuruat","source_start":2325.27,"source_end":2388.57,"phrases":[[0,1.18,"Ab yeh kahani Sakina ki"],[1.18,3.68,"jo ek chhoti si chai ki dukan chalati thi."],[3.68,6.56,"Ek barish ki raat dukan mein pani bhar gaya"],[6.56,9.08,"aur sab saman kharab ho gaya."],[9.08,10.98,"Sakina subah jab dukan par pohanchi"],[10.98,13.04,"to us ka dil bhari tha."],[13.04,15.48,"Us ne ek kursi par baith kar aankhein band kar lein."],[15.48,17.9,"Use laga ke ab sab khatam ho gaya."],[17.9,20.2,"Phir us ne ek purani aadat yaad ki."],[20.2,23.4,"Woh har raat sone se pehle teen cheezein likhti thi"],[23.4,25.26,"jin ke liye woh shukrguzar thi."],[25.26,27.2,"Us din us ne sochne ki koshish ki."],[27.2,30.56,"Us ne socha mere paas ek chhoti si jagah hai"],[30.56,32.24,"jahan main kaam kar sakti hoon."],[32.24,33.74,"Mere hath sehatmand hain."],[33.74,36.58,"Mohalle ke log abhi bhi mujhe pehchante hain"],[36.58,38.2,"aur mujhe madad ki umeed hai."],[38.2,40.56,"Us ne apni list mein nayi cheezein likhein."],[40.56,42.36,"Phir woh dukan saaf karne lagi."],[42.36,44.9,"Kuch dost aaye aur hath batane lage."],[44.9,47.92,"Teen hafton mein dukan phir se khul gayi"],[47.92,50.18,"aur chai ki khushboo lauti."],[50.18,53.14,"Sabaq yeh hai ke shukrguzari mushkil waqt mein"],[53.14,55.1,"sab se taqatwar cheez hai."],[55.1,57.76,"Jo cheezein aap ke paas hain unhein pehchaniye"],[57.76,60.14,"kyunke wahi aap ki asli buniyad hai."],[60.14,63.3,"Shukr aap ko dobara khare hone ki himmat deta hai."]],"visuals":{"primary":"kahani/footage/story-25/story-25-tea.mp4","assets":[{"file":"story-25-tea.mp4","url":"https://www.pexels.com/video/close-up-of-person-pouring-tea-into-glass-9888679/"},{"file":"story-25-rain.mp4","url":"https://www.pexels.com/video/close-up-of-raindrops-on-glass-12742709/"},{"file":"story-25-journal.mp4","url":"https://www.pexels.com/video/video-of-a-person-writing-6566559/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative tea pouring, rainy window and journaling, not actual Sakina or her shop. No recognizable faces or religious figures. All stock audio removed; preserve source narration and any existing bed, add no music."}};D=round(spec['source_end']-spec['source_start'],3)
def ff(*a):subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2',*map(str,a)],check=True)
def cap(a):return subprocess.run(a,check=True,capture_output=True,text=True)
NL=chr(10);BS=chr(92)
def tm(t,ass=False):
    h=int(t//3600);m=int(t//60)%60;s=t%60
    return f'{h}:{m:02d}:{s:05.2f}' if ass else f'{h:02d}:{m:02d}:{int(s):02d},{round((s%1)*1000):03d}'
header='[Script Info]'+NL+'ScriptType: v4.00+'+NL+'PlayResX: 1080'+NL+'PlayResY: 1920'+NL+'[V4+ Styles]'+NL+'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding'+NL+'Style: Default,DejaVu Sans,60,&H00FFFFFF,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,2,95,95,480,1'+NL+'Style: Title,DejaVu Sans,74,&H0077C2E7,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,5,95,95,0,1'+NL+'[Events]'+NL+'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'+NL
lines=[];srt=[]
for i,(a,b,txt) in enumerate(spec['phrases'],1):
    wrapped=textwrap.wrap(txt,28);tag='{'+BS+'kf'+str(max(1,round((b-a)*100)))+'}'
    lines.append(f'Dialogue: 1,{tm(a,True)},{tm(b,True)},Default,,0,0,0,,'+tag+(BS+'N').join(wrapped))
    srt.append(str(i)+NL+tm(a)+' --> '+tm(b)+NL+txt+NL)
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,SAKINA:'+BS+'NSHUKR SE'+BS+'NNAYI SHURUAT',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-25.ass';ass.write_text(header+NL.join(lines));(root/'captions-25.srt').write_text(NL.join(srt));(root/'transcription-25.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-25.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-25/story-25-rain.mp4','kahani/footage/story-25/story-25-journal.mp4']
sequence=[0,1,1,1,1,2,2,2,0,0,2,2,2,0,0,0,2,0,0,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 vf+=',scale=1120:1990,crop=1080:1920:x=20:y=35'
 ff('-ss',(i%3)*2,'-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=250:enable='lt(t,4)',ass=kahani/captions-25.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-25.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-25.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-25';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',25),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-25-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-25.json').write_text(json.dumps({'story':25,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2324.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'25-start-check.mp3')
ff('-ss',2387.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'25-end-check.mp3')
