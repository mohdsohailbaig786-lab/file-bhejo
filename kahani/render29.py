import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache29'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":29,"title":"Gul Khan: mehnat ki izzat","source_start":2564.27,"source_end":2626.83,"phrases":[[0,1.32,"Yeh kahani Gul Khan ki,"],[1.32,4.6,"jo ek purane bazaar mein jooton ki marammat karta tha."],[4.6,6.56,"Woh subah sab se pehle dukan kholta"],[6.56,8.86,"aur raat sab se aakhir mein band karta."],[8.86,11.94,"Us ke haath par sookhi mitti aur chamri ke nishan the."],[12.36,13.4,"Log aksar kehte the"],[13.4,14.88,"Gul Khan itni mehnat kyun?"],[14.88,16.1,"Joote to bik hi jate hain."],[16.1,17.78,"Gul Khan ka jawab hota"],[17.78,19.84,"mere paas sirf ek hi cheez hai"],[19.84,21.2,"aur woh meri mehnat hai."],[21.2,22.52,"Main use bechne ke liye nahi"],[22.52,24.66,"balke izzat se jeene ke liye karta hoon."],[25.18,27.88,"Ek din ek bachcha apne purane joote le kar aaya"],[27.88,29.82,"jo ek saal se toot chuke the."],[29.82,32.04,"Gul Khan ne unhein bilkul naya bana diya."],[32.04,33.48,"Bachche ki maa ne poocha"],[33.48,34.44,"kitne paise doon?"],[34.94,37.26,"Gul Khan ne kaha aap ka shukriya kaafi hai."],[37.26,39,"Bachche ne woh joote pehne"],[39,40.14,"aur khushi se bhaag gaya."],[40.14,42.08,"Yeh baat mohalle mein phail gayi"],[42.08,44.02,"aur log door door se un ke paas aane lage."],[44.74,46.84,"Gul Khan ne kabhi kaam ko chhota nahi samjha."],[46.84,49.6,"Unki mehnat ne unhein itna bharosemand bana diya"],[49.6,52.28,"ke aaj un ke bete bhi un ke saath kaam karte hain."],[52.84,53.84,"Sabaq yeh hai"],[53.84,56.18,"ke mehnat ka asal inaam wohi izzat hai"],[56.18,57.86,"jo aap ke kaam se milti hai."],[57.86,59.56,"Kaam chhota ho ya bara"],[59.56,62.56,"use poori lagan se karne wala hamesha aage nikalta hai."]],"visuals":{"primary":"kahani/footage/story-29/15717711_1080_1920_30fps.mp4","assets":[{"file":"15717711_1080_1920_30fps.mp4","url":"https://www.pexels.com/video/shoemaker-crafting-leather-shoe-with-skill-37101643/"},{"file":"5756315-hd_1080_1920_30fps.mp4","url":"https://www.pexels.com/video/a-shoemaker-polishing-the-leather-5756315/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative hands stitching and polishing shoes, not actual Gul Khan. No faces or religious figures; stock audio removed; existing source bed retained. No music added."}};D=round(spec['source_end']-spec['source_start'],3)
def ff(*a):subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2',*map(str,a)],check=True)
def cap(a):return subprocess.run(a,check=True,capture_output=True,text=True)
NL=chr(10);BS=chr(92)
def tm(t,ass=False):
    h=int(t//3600);m=int(t//60)%60;s=t%60
    return f'{h}:{m:02d}:{s:05.2f}' if ass else f'{h:02d}:{m:02d}:{int(s):02d},{round((s%1)*1000):03d}'
header='[Script Info]'+NL+'ScriptType: v4.00+'+NL+'PlayResX: 1080'+NL+'PlayResY: 1920'+NL+'[V4+ Styles]'+NL+'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding'+NL+'Style: Default,DejaVu Sans,60,&H00FFFFFF,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,2,95,95,480,1'+NL+'Style: Title,DejaVu Sans,74,&H0077C2E7,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,5,95,95,0,1'+NL+'[Events]'+NL+'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'+NL
lines=[];srt=[]
for i,(a,b,txt) in enumerate(spec['phrases'],1):
    wrapped=textwrap.wrap(txt,29);tag='{'+BS+'kf'+str(max(1,round((b-a)*100)))+'}'
    lines.append(f'Dialogue: 1,{tm(a,True)},{tm(b,True)},Default,,0,0,0,,'+tag+(BS+'N').join(wrapped))
    srt.append(str(i)+NL+tm(a)+' --> '+tm(b)+NL+txt+NL)
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,GUL KHAN:'+BS+'NMEHNAT KI IZZAT',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-29.ass';ass.write_text(header+NL.join(lines));(root/'captions-29.srt').write_text(NL.join(srt));(root/'transcription-29.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-29.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-29/5756315-hd_1080_1920_30fps.mp4']
sequence=[0,1,0,1,0,1,0,1,0,0,1,0,1,0,1,0,1,0,1,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 vf+=',scale=1120:1990,crop=1080:1920:x=20:y=35,setsar=1'
 if n==2:vf+=",zoompan=z='min(zoom+0.0004,1.05)':d=1:s=1080x1920:fps=30,setsar=1"
 ff('-ss',(i%3)*2,'-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=29:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=29:x=(w-tw)/2:y=290:enable='lt(t,4)',ass=kahani/captions-29.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2900k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-29.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','129k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-29.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-29';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',27),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-29-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-29.json').write_text(json.dumps({'story':29,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2563.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'29-start-check.mp3')
ff('-ss',2625.5,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'29-end-check.mp3')
