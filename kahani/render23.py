import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache23'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":23,"title":"Rehan: apni awaaz par yaqeen","source_start":2197.69,"source_end":2266.21,"phrases":[[0,1.3,"Ab ek kahani Rehan ki"],[1.3,4.2,"jo ek chhote shehar ke school mein parhta tha."],[4.2,6.48,"Rehan ki awaaz bohat pyari thi"],[6.48,7.98,"lekin jab woh pehli baar"],[7.98,9.58,"school ke function mein gaane laga"],[9.58,11.28,"to kuch bachon ne hans diya."],[11.28,13.28,"Ek teacher ne bhi kaha"],[13.28,15.58,"beta tum gaane ki koshish mat karo"],[15.58,17.3,"yeh tumhara kaam nahi hai."],[17.3,19.48,"Rehan ka dil toot gaya."],[19.48,23.58,"Woh ghar aaya aur kai din tak kuch nahi gaya."],[23.58,25.88,"Lekin Rehan ke andar ek awaaz thi"],[25.88,27.08,"jo kehti thi"],[27.08,29.68,"mujhe ek mauqa aur dena hai."],[29.68,32.24,"Woh raat ko chhat par ja kar gaata"],[32.24,33.7,"woh apne aap ko sunta"],[33.7,35.74,"aur apni ghaltiyan pehchanta."],[35.74,37.58,"Us ne ek purane radio se"],[37.58,38.84,"gaane sunne shuru kiye"],[38.84,41.52,"aur har lafz ko dobara gaya."],[41.52,43.38,"Ek saal baad us ne"],[43.38,45.58,"ek mohalle ki mehfil mein apna gaana pesh kiya."],[45.58,48.26,"Is baar kisi ne nahi hansa."],[48.26,50.22,"Log khamosh ho gaye"],[50.22,51.62,"phir taliyan bajane lage."],[51.62,53.62,"Woh awaaz dil tak pohanchi"],[53.62,56.18,"kyunke us mein mehnat aur yaqeen"],[56.18,58.28,"dono shamil the."],[58.28,59.58,"Sabaq yeh hai ke"],[59.58,61.98,"doosre aap ki qabiliyat ko kam samajh sakte hain"],[61.98,64.94,"lekin aap ko apne aap par yaqeen rakhna hai."],[64.94,66.52,"Jo aap ke andar hai"],[66.52,68.52,"woh waqt ke sath bahar aata hai."]],"visuals":{"primary":"kahani/footage/story-23/story-23-microphone.mp4","assets":[{"file":"story-23-microphone.mp4","url":"https://www.pexels.com/video/professional-microphones-in-a-recording-studio-12330883/"},{"file":"story-23-radio.mp4","url":"https://www.pexels.com/video/person-turning-on-the-radio-6077617/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative microphone and old-radio footage, not actual Rehan or his school. No faces or religious figures. Branding masked/cropped; verify final export. All stock audio removed; only original owner audio retained."}};D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,REHAN:'+BS+'NAPNI AWAAZ'+BS+'NPAR YAQEEN',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-23.ass';ass.write_text(header+NL.join(lines));(root/'captions-23.srt').write_text(NL.join(srt));(root/'transcription-23.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-23.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-23/story-23-radio.mp4']
sequence=[0,0,1,0,0,1,0,0,0,0,1,1,1,0,0,0,0,1,0,0,0,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 if n==0:vf='crop=620:1800:0:600,scale=1120:3252,crop=1080:1920:20:500,setsar=1,fps=30,format=yuv420p'
 if n==1:vf+=',setpts=1.3*PTS,fps=30'
 ff('-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=230:enable='lt(t,4)',ass=kahani/captions-23.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.6:level=false:attack=5:release=50,aresample=48000,volume=2dB,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-23.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-23.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-23';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',23),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-23-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-23.json').write_text(json.dumps({'story':23,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2196.4,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'23-start-check.mp3')
ff('-ss',2264.7,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'23-end-check.mp3')
