import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache31'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":31,"title":"Abbu ka khat","source_start":2685.11,"source_end":2753.61,"phrases":[[0,1.8,"Ab ek kahani Abbu ke khat ki."],[1.8,5.6,"Ek naujawan Salman shehar mein naukri karne aaya,"],[5.6,8.26,"jahan kiraye ka chhota sa kamra tha"],[8.26,10.16,"aur kaam bhi mushkil tha."],[10.16,11.28,"Woh akela tha"],[11.28,14.02,"aur kai raatein use ghar ki yaad satati thi."],[14.02,17.34,"Har mahine us ke Abbu ek chhota sa khat bhejte."],[17.34,19.78,"Khat mein koi bari baat nahi hoti thi."],[19.78,22.82,"Likha hota, beta apna khayal rakhna."],[22.82,25.14,"Daal chawal kam mat khana"],[25.14,25.96,"aur yaad rakhna,"],[25.96,29.54,"tum jahan bhi ho hamari dua tumhare saath hai."],[29.54,31.26,"Salman ek baar jhunjhla gaya"],[31.26,34.08,"aur socha ke kaash woh wapas chala jaye."],[34.08,37.32,"Lekin phir us ne Abbu ka khat dobara parha."],[37.32,41.46,"Use yaad aaya ke Abbu ne kabhi bhi shikayat nahi ki thi."],[41.46,43.92,"Unhon ne kabhi nahi kaha ke ghar aa jao."],[43.92,46.96,"Woh sirf kehte the ke himmat mat haarna."],[46.96,49.26,"Salman ne ek saal mehnat ki,"],[49.26,51,"phir ek behtar kaam mila."],[51,52.68,"Jab woh pehli tankhwah ghar bheja,"],[52.68,55.12,"to Abbu ne phone par bas itna kaha,"],[55.12,56.68,"Shabash beta."],[57.26,60.58,"Sabaq yeh hai ke ghar ke bare apni mohabbat lafzon se nahi,"],[60.58,62.84,"dua aur yaad se dikhate hain."],[62.84,65.9,"Aur jo log aap ko sab se zyada yaad karte hain,"],[65.9,68.5,"woh hamesha aap ki himmat ka sabab hote hain."]],"visuals":{"primary":"kahani/footage/story-31/7317430-hd_1080_1920_25fps.mp4","assets":[{"file":"7317430-hd_1080_1920_25fps.mp4","url":"https://www.pexels.com/video/brown-enveloped-with-lettter-inside-7317430/"},{"file":"19193293-hd_1080_1920_30fps.mp4","url":"https://www.pexels.com/video/living-room-19193293/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative letter opening and lonely room, not actual Salman or father. No faces or religious figures. Existing source music retained; stock sound removed; no music added. Room stock is slow lighting movement, enhanced by gentle zoom."}};D=round(spec['source_end']-spec['source_start'],3)
def ff(*a):subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2',*map(str,a)],check=True)
def cap(a):return subprocess.run(a,check=True,capture_output=True,text=True)
NL=chr(10);BS=chr(92)
def tm(t,ass=False):
    h=int(t//3600);m=int(t//60)%60;s=t%60
    return f'{h}:{m:02d}:{s:05.2f}' if ass else f'{h:02d}:{m:02d}:{int(s):02d},{round((s%1)*1000):03d}'
header='[Script Info]'+NL+'ScriptType: v4.00+'+NL+'PlayResX: 1080'+NL+'PlayResY: 1920'+NL+'[V4+ Styles]'+NL+'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding'+NL+'Style: Default,DejaVu Sans,60,&H00FFFFFF,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,2,95,95,480,1'+NL+'Style: Title,DejaVu Sans,74,&H0077C2E7,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,5,95,95,0,1'+NL+'[Events]'+NL+'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'+NL
lines=[];srt=[]
for i,(a,b,txt) in enumerate(spec['phrases'],1):
    wrapped=textwrap.wrap(txt,31);tag='{'+BS+'kf'+str(max(1,round((b-a)*100)))+'}'
    lines.append(f'Dialogue: 1,{tm(a,True)},{tm(b,True)},Default,,0,0,0,,'+tag+(BS+'N').join(wrapped))
    srt.append(str(i)+NL+tm(a)+' --> '+tm(b)+NL+txt+NL)
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,ABBU KA KHAT',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-31.ass';ass.write_text(header+NL.join(lines));(root/'captions-31.srt').write_text(NL.join(srt));(root/'transcription-31.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-31.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-31/19193293-hd_1080_1920_30fps.mp4']
sequence=[0,1,1,1,0,0,0,0,0,1,0,0,0,1,0,1,0,0,1,0,0,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 vf+=',scale=1120:1990,crop=1080:1920:x=20:y=35,setsar=1'
 if n==1:vf+=",zoompan=z='min(zoom+0.0004,1.05)':d=1:s=1080x1920:fps=30,setsar=1"
 ff('-ss',(i%3)*2,'-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=31:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=31:x=(w-tw)/2:y=310:enable='lt(t,4)',ass=kahani/captions-31.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','3100k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-31.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','131k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-31.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-31';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',29),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-31-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-31.json').write_text(json.dumps({'story':31,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2684.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'31-start-check.mp3')
ff('-ss',2752.4,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'31-end-check.mp3')
