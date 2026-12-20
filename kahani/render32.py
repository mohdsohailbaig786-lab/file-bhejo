import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache32'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":32,"title":"Nadia: stage ke darr se aage","source_start":2753.61,"source_end":2825.01,"phrases":[[0,2.66,"Ab ek kahani Nadia ki jise school mein"],[2.66,4.98,"stage par bolne se bohot darr lagta tha."],[4.98,7.94,"Jab bhi teacher kisi ko class ke saamne bolne ko kehti,"],[7.94,11.02,"Nadia ki hatheliyan paseene se bhar jaati thi."],[11.02,14.24,"Ek din use school ke annual function mein"],[14.24,16.08,"ek chhoti si speech deni thi."],[16.08,18.98,"Woh raat bhar bistar par karwatein badalti rahi."],[18.98,20.42,"Us ne sochna shuru kiya,"],[20.7,22.5,"main kyun itni kamzor hoon?"],[22.5,24.34,"Us ne ek raasta chuna."],[24.84,27.8,"Woh har roz shaam ko ghar ke aaine ke saamne"],[27.8,29.64,"khari hoti aur apni speech bolti."],[29.64,31.88,"Pehle din us ki awaaz kaanpti thi."],[31.88,35.24,"Doosre hafte mein woh ruk ruk kar bolti thi."],[35.24,37.96,"Teesre hafte mein us ne kaaghaz dekhna chhor diya."],[37.96,40.96,"Us ne apni Ammi ko bhi apne saamne bitha kar sunaya."],[40.96,42.28,"Ammi ne kaha,"],[42.28,43.96,"tum to kamaal bolti ho."],[44.78,46.78,"Function ke din Nadia stage par gayi."],[46.78,48.42,"Us ne do lafz bole,"],[48.42,49.94,"phir ek lamha ruki,"],[49.94,52.92,"aur phir poori speech bina ruke pesh ki."],[52.92,55.16,"Hall mein taaliyan goonj gayi."],[55.16,56.7,"Nadia ne socha,"],[56.7,58.94,"jis darr se main itna bhaagti thi,"],[58.94,60.14,"woh sirf mere andar tha,"],[60.53,60.94,"baahar nahi."],[61.7,62.66,"Sabaq yeh hai"],[62.66,65.1,"ke darr aksar sirf ek soch hota hai."],[65.1,67.8,"Use chhota karne ka sab se achha tareeqa hai"],[67.8,69.8,"ke aap us ke saamne khare hon"],[69.8,71.4,"aur chhote chhote qadam uthayein."]],"visuals":{"primary":"kahani/footage/story-23/story-23-microphone.mp4","assets":[{"file":"kahani/footage/story-23/story-23-microphone.mp4","url":"https://www.pexels.com/video/professional-microphones-in-a-recording-studio-12330883/"},{"file":"14879057_1920_1080_30fps.mp4","url":"https://www.pexels.com/video/elegant-empty-concert-hall-interior-view-35122004/","trim":"Use1.2–4.8s only, exclude initial dark lighting change."},{"file":"kahani/footage/story-31/19193293-hd_1080_1920_30fps.mp4","url":"https://www.pexels.com/video/living-room-19193293/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative microphone, empty hall and quiet room; not actual Nadia or school. No recognizable people or religious figures. Original source bed retained, stock audio removed, no added music. Tight grille-only microphone crop used to exclude all body branding after playback review."}};D=round(spec['source_end']-spec['source_start'],3)
def ff(*a):subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2',*map(str,a)],check=True)
def cap(a):return subprocess.run(a,check=True,capture_output=True,text=True)
NL=chr(10);BS=chr(92)
def tm(t,ass=False):
    h=int(t//3600);m=int(t//60)%60;s=t%60
    return f'{h}:{m:02d}:{s:05.2f}' if ass else f'{h:02d}:{m:02d}:{int(s):02d},{round((s%1)*1000):03d}'
header='[Script Info]'+NL+'ScriptType: v4.00+'+NL+'PlayResX: 1080'+NL+'PlayResY: 1920'+NL+'[V4+ Styles]'+NL+'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding'+NL+'Style: Default,DejaVu Sans,60,&H00FFFFFF,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,2,95,95,480,1'+NL+'Style: Title,DejaVu Sans,74,&H0077C2E7,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,5,95,95,0,1'+NL+'[Events]'+NL+'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'+NL
lines=[];srt=[]
for i,(a,b,txt) in enumerate(spec['phrases'],1):
    wrapped=textwrap.wrap(txt,32);tag='{'+BS+'kf'+str(max(1,round((b-a)*100)))+'}'
    lines.append(f'Dialogue: 1,{tm(a,True)},{tm(b,True)},Default,,0,0,0,,'+tag+(BS+'N').join(wrapped))
    srt.append(str(i)+NL+tm(a)+' --> '+tm(b)+NL+txt+NL)
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,NADIA:'+BS+'NSTAGE KE DARR SE AAGE',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-32.ass';ass.write_text(header+NL.join(lines));(root/'captions-32.srt').write_text(NL.join(srt));(root/'transcription-32.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-32.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-32/14879057_1920_1080_30fps.mp4','kahani/footage/story-31/19193293-hd_1080_1920_30fps.mp4']
sequence=[0,1,0,1,0,2,2,0,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 vf+=',scale=1120:1990,crop=1080:1920:x=20:y=35,setsar=1'
 if n==0:vf='crop=620:650:0:600,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p'
 if n==2:vf+=",zoompan=z='min(zoom+0.0004,1.05)':d=1:s=1080x1920:fps=30,setsar=1"
 ff('-ss',(1.2 if n==1 else (i%3)*2),'-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=32:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=32:x=(w-tw)/2:y=320:enable='lt(t,4)',ass=kahani/captions-32.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','3200k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-32.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','132k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-32.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-32';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',29),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-32-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-32.json').write_text(json.dumps({'story':32,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2752.4,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'32-start-check.mp3')
ff('-ss',2823.8,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'32-end-check.mp3')
