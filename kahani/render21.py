import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache21'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":21,"title":"Kisan ke chaar bete","source_start":2078.15,"source_end":2139.5,"phrases":[[0,1.78,"Ab ek purani kahani jo"],[1.78,4.16,"dadi maan ne ek bachche ko sunai thi."],[4.16,6.3,"Ek kisan ke chaar bete the."],[6.3,8.36,"Woh aksar aapas mein larte rehte"],[8.36,10.34,"aur har ek apni marzi chalata."],[10.34,12.28,"Kisan ko fikr thi ke us ke baad"],[12.28,13.88,"ghar kaise chalega."],[13.88,15.86,"Ek din us ne apne bachchon ko bulaya"],[15.86,17.78,"aur kaha mere saath aao."],[17.78,20.3,"Us ne ek lakri ka gatthar mangwaya"],[20.3,22.4,"jis mein kaafi lakriyan bandhi hui thin."],[22.4,24.44,"Phir us ne sab bachchon ko kaha"],[24.44,25.68,"ise toro."],[25.68,27.24,"Sab ne koshish ki lekin"],[27.24,29.16,"koi bhi gatthar nahi tor saka."],[29.16,31.6,"Phir kisan ne gatthar khol diya aur"],[31.6,34.04,"lakriyon ko ek ek kar ke tor diya."],[34.04,36.04,"Woh aasani se toot gain."],[36.04,37.32,"Kisan ne kaha dekho"],[37.32,39.08,"jab tum akele ho to"],[39.08,40.7,"tum aasani se toot sakte ho."],[40.7,42.58,"Lekin jab tum ek saath ho"],[42.58,44.52,"to koi tumhein nahi tor sakta."],[44.52,46.32,"Bachchon ne baat samajh li."],[46.32,48.7,"Unhon ne ek doosre ka saath dena shuru kiya"],[48.7,50.44,"aur ghar phir se mazboot ho gaya."],[50.44,52.14,"Sabaq yeh hai ke"],[52.14,54.66,"gharana aap ki sab se bari taqat hai."],[54.66,56.3,"Ek doosre ki izzat"],[56.3,58.06,"sabr aur saath"],[58.06,59.78,"yeh sab kisi bhi mushkil"],[59.78,61.35,"ka muqabla karne ke liye kaafi hai."]],"visuals":{"primary":"kahani/footage/story-21/story-21-firewood.mp4","source":"https://www.pexels.com/video/pile-of-firewood-in-natural-setting-36906446/","license":"Pexels License https://www.pexels.com/license/","note":"Illustrative dry branches, not documentary footage. Stock audio removed. Second bundle clip upload failed after browser recovery; committed firewood used instead."}};D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,KISAN KE'+BS+'NCHAAR BETE',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-21.ass';ass.write_text(header+NL.join(lines));(root/'captions-21.srt').write_text(NL.join(srt));(root/'transcription-21.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-21.json').write_text(json.dumps(spec,indent=2))
clips=[]
for i in range(20):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1200:2134:force_original_aspect_ratio=increase,crop=1200:2134:x=(in_w-out_w)*%s:y=0,zoompan=z='1.04+on*0.0012':x='(iw-iw/zoom)*%s':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p" % ([0.1,0.5,0.9][i%3],0.15 if i%2 else 0.85)
 ff('-ss',(i*1.3)%24,'-i',spec['visuals']['primary'],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=230:enable='lt(t,4)',ass=kahani/captions-21.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-21.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-21.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-21';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',23),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-21-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-21.json').write_text(json.dumps({'story':21,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2077.5,'-i',source,'-t',2.5,'-c:a','libmp3lame','-b:a','96k',bd/'21-start-check.mp3')
ff('-ss',2138.5,'-i',source,'-t',3,'-c:a','libmp3lame','-b:a','96k',bd/'21-end-check.mp3')
