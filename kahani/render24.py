import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache24'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":24,"title":"Baans: posheeda jarein","source_start":2266.21,"source_end":2325.43,"phrases":[[0,2.34,"Ek kahani jo ek bamboo ke darakht ki hai"],[2.34,5.86,"jise log aksar sabr ki misaal ke taur par sunate hain."],[5.86,7.08,"Kehte hain ke jab koi kisan"],[7.08,8.34,"bamboo ka beej bota hai"],[8.34,9.96,"to pehle chaar saal tak"],[9.96,11.8,"zameen ke upar kuch bhi nazar nahi aata."],[11.8,13.9,"Woh roz pani deta hai"],[13.9,16,"khaad dalta hai aur intezar karta hai."],[16,17.5,"Lekin zameen ke neeche"],[17.5,20,"jarein phail rahi hoti hain."],[20,21.24,"Phir paanchwein saal mein"],[21.24,22.76,"sirf chhe hafton mein"],[22.76,26.06,"bamboo ka darakht kai foot unchai tak barh jata hai."],[26.06,28.86,"Log hairan hote hain ke yeh achanak kaise hua?"],[28.86,31.2,"Asal mein yeh achanak nahi tha."],[31.2,33.64,"Woh saal jo bahar se khali lagte the"],[33.64,36.62,"asal mein jarein banane ke saal the."],[36.62,38.38,"Is kahani se hum seekhte hain ke"],[38.38,39.64,"bohat se kaam aise hote hain"],[39.64,41.72,"jin ka nateeja foran nazar nahi aata."],[41.72,43.26,"Mehnat jari rakhni hoti hai"],[43.26,44.72,"chahe koi tareef na kare"],[44.72,46.12,"chahe nateeja chhupa ho."],[46.12,48,"Agar jarein mazboot hon"],[48,49.52,"to woh waqt aata hai"],[49.52,52.28,"jab sab kuch ek sath khilta hai."],[52.28,53.3,"Sabaq yeh hai ke"],[53.3,56.12,"apni mehnat ko dekhne ka intezar mat kijiye."],[56.12,57.5,"Mehnat ka asal kaam wahi hai"],[57.5,59.22,"jo aap ki jarein banata hai."]],"visuals":{"primary":"kahani/footage/story-24/story-24-bamboo.mp4","assets":[{"file":"story-24-bamboo.mp4","url":"https://www.pexels.com/video/bamboo-trees-swaying-with-the-wind-1494250/"},{"file":"story-24-watering.mp4","url":"https://www.pexels.com/video/person-watering-a-flower-7782517/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative bamboo and plant-care footage. Watering a flower symbolizes patient care; not literal bamboo seed growth. Narration is a motivational parable, not botanical instruction. No faces/religious figures; all stock audio removed."}};D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,BAANS:'+BS+'NPOSHEEDA JAREIN',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-24.ass';ass.write_text(header+NL.join(lines));(root/'captions-24.srt').write_text(NL.join(srt));(root/'transcription-24.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-24.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-24/story-24-watering.mp4']
sequence=[0,1,1,1,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0]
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
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=240:enable='lt(t,4)',ass=kahani/captions-24.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-24.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-24.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-24';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',24),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-24-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-24.json').write_text(json.dumps({'story':24,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2264.8,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'24-start-check.mp3')
ff('-ss',2324.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'24-end-check.mp3')
