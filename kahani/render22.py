import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache22'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":22,"title":"Farhan: waqt ki qadr","source_start":2139.5,"source_end":2197.85,"phrases":[[0,2.25,"Ab waqt ki qeemat ke bare mein ek kahani."],[2.25,4.97,"Farhan ek daftar mein kaam karta tha"],[4.97,7.71,"aur us ke paas har din aath ghante the."],[7.71,8.97,"Lekin woh aksar kehta tha"],[8.97,10.39,"mere paas waqt nahi hai."],[10.39,12.65,"Woh subah ki chai pe ghanta guzarta"],[12.65,15.03,"phir mobile par ghanton scroll karta"],[15.03,18.17,"aur shaam ko thak kar sab kuch kal par chhor deta."],[18.17,20.59,"Ek din us ke boss ne use ek chhoti si ghari di."],[20.59,21.95,"Boss ne kaha"],[21.95,23.93,"is mein ek hafte ka hisaab likho"],[23.93,26.81,"ke tum apna waqt kahan guzar rahe ho."],[26.81,28.43,"Farhan ne pehle to bahana banaya"],[28.43,30.49,"lekin phir us ne sach likhna shuru kiya."],[30.49,31.93,"Us ne dekha"],[31.93,35.03,"ke roz ke do ghante bekaar ki cheezon mein jate hain."],[35.03,37.31,"Us ne ek chhota sa badlav kiya."],[37.31,39.35,"Woh bekaar ke do ghanton mein se"],[39.35,40.85,"ek ghanta seekhne mein lagane laga."],[40.85,42.91,"Pehle hafte mein us ne"],[42.91,44.91,"ek nayi zubaan ke kuch lafz yaad kiye."],[44.91,46.43,"Teen mahine baad"],[46.43,48.61,"woh ek behtar kaam par tha."],[48.61,49.87,"Sabaq yeh hai ke"],[49.87,51.69,"waqt sab ke paas barabar hota hai"],[51.69,53.81,"lekin us ka hisaab sab nahi rakhte."],[53.81,56.17,"Jo log apne waqt ka hisaab rakhte hain"],[56.17,58.35,"woh zindagi mein sab se aage nikalte hain."]],"visuals":{"primary":"kahani/footage/story-22/story-22-clock.mp4","assets":[{"file":"story-22-clock.mp4","url":"https://www.pexels.com/video/racking-focus-on-an-old-clock-4169072/"},{"file":"story-22-coffee.mp4","url":"https://www.pexels.com/video/close-up-view-of-a-coffee-in-a-cup-4975681/"},{"file":"story-22-writing.mp4","url":"https://www.pexels.com/video/close-up-view-of-a-person-writing-notes-on-her-notebook-6929056/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative time, break and writing footage; not actual Farhan. Coffee stands for a break, not literal chai. Notebook theme text is unrelated and blurred. All stock audio removed; original narration bed retained."}};D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,FARHAN:'+BS+'NWAQT KI QADR',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-22.ass';ass.write_text(header+NL.join(lines));(root/'captions-22.srt').write_text(NL.join(srt));(root/'transcription-22.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-22.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-22/story-22-coffee.mp4','kahani/footage/story-22/story-22-writing.mp4']
sequence=[0,2,0,1,0,0,0,2,2,2,0,2,2,2,0,0,2,0,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 if n==2:vf+=',setpts=1.5*PTS,gblur=sigma=12,fps=30'
 ff('-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=230:enable='lt(t,4)',ass=kahani/captions-22.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-22.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-22.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-22';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',23),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-22-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-22.json').write_text(json.dumps({'story':22,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2138.5,'-i',source,'-t',3,'-c:a','libmp3lame','-b:a','96k',bd/'22-start-check.mp3')
ff('-ss',2196.5,'-i',source,'-t',3,'-c:a','libmp3lame','-b:a','96k',bd/'22-end-check.mp3')
