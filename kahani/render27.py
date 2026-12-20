import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache27'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":27,"title":"Tariq: naukri ke baad naya raasta","source_start":2447.15,"source_end":2504.45,"phrases":[[0,1.18,"Ab ek kahani Tariq ki,"],[1.18,4.14,"jo 45 saal ki umar mein ek factory mein kaam karte the."],[4.62,5.92,"Achanak factory band ho gayi"],[5.92,7.56,"aur Tariq ki naukri chali gayi."],[7.56,9.48,"Ghar mein teen bachche the"],[9.48,11.48,"aur sab ko lagta tha ke ab kya hoga."],[12.3,14.14,"Tariq kai raat jaag kar sochte rahe."],[14.14,17.48,"Unhein laga ke unki zindagi ki kahani yahin khatam ho gayi hai."],[18.28,21.9,"Lekin ek subah Tariq ne apni biwi ke saath chai pi aur kaha"],[22.26,23.56,"hum khatam nahi huye,"],[23.56,24.98,"sirf ek baab band hua hai."],[24.98,27.1,"Un ke paas ek purani cycle thi."],[27.1,29.7,"Woh us par sabziyan rakh kar mohalle mein bechne lage."],[29.7,31.72,"Pehle din bohat kam bikri hui."],[31.72,33.74,"Doosre din thori zyada."],[33.74,36.1,"Tariq har roz logon ke chehre parhte"],[36.1,37.48,"aur unki zaroorat samajhte."],[38.32,42.04,"Chhe mahine ke andar unki chhoti si sabzi ki dukan ban gayi."],[42.04,43.74,"Aaj un ke paas do naukar hain"],[43.74,46.06,"aur Tariq khud har subah sabzi mandi jate hain."],[46.66,49.18,"Sabaq yeh hai ke naukri ka khatam hona"],[49.5,50.9,"zindagi ka khatam hona nahi hota."],[50.9,53.28,"Naye raaste hamesha maujood hote hain."],[53.28,55.96,"Jo log haar ko sirf ek mor samajhte hain,"],[55.96,57.3,"woh aage ka raasta bana lete hain."]],"visuals":{"primary":"kahani/footage/story-27/story-27-peppers.mp4","assets":[{"file":"story-27-peppers.mp4","url":"https://www.pexels.com/video/boxes-of-different-type-of-peppers-6279746/"},{"file":"5228664-hd_1280_720_24fps.mp4","url":"https://www.pexels.com/video/close-up-of-a-bicycle-wheel-5228664/"},{"file":"10039758-hd_1280_720_24fps.mp4","url":"https://www.pexels.com/video/lettuce-and-potatoes-on-market-stall-10039758/"},{"file":"../story-25/story-25-tea.mp4","url":"https://www.pexels.com/video/close-up-of-person-pouring-tea-into-glass-9888679/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative market produce, bicycle wheel and tea, not actual Tariq or his shop. No recognizable faces or religious figures. All stock audio removed. Source bed retained; no music added."}};D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,TARIQ:'+BS+'NNAUKRI KE BAAD'+BS+'NNAYA RAASTA',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-27.ass';ass.write_text(header+NL.join(lines));(root/'captions-27.srt').write_text(NL.join(srt));(root/'transcription-27.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-27.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-27/5228664-hd_1280_720_24fps.mp4','kahani/footage/story-27/10039758-hd_1280_720_24fps.mp4','kahani/footage/story-25/story-25-tea.mp4']
sequence=[0,1,0,1,0,3,3,1,0,2,0,2,0,2,0,1,0,2]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 vf+=',scale=1120:1990,crop=1080:1920:x=20:y=35,setsar=1'
 ff('-ss',(i%3)*2,'-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx274','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx274','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=270:enable='lt(t,4)',ass=kahani/captions-27.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx274','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-27.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-27.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-27';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',29),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-27-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-27.json').write_text(json.dumps({'story':27,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2446.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'27-start-check.mp3')
ff('-ss',2503.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'27-end-check.mp3')
