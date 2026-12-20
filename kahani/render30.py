import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache30'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":30,"title":"Doctor Naila: khidmat ki roshni","source_start":2626.83,"source_end":2685.11,"phrases":[[0,1.88,"Ek kahani Doctor Naila ki,"],[1.88,3.7,"jo ek chhote gaon ke clinic mein"],[3.7,5.78,"tees saal tak mareezon ka ilaaj karti rahi."],[5.78,8.82,"Woh shehar ki ek bari hospital mein bhi kaam kar sakti thi"],[8.82,10.26,"lekin us ne gaon ko chuna."],[10.26,13.04,"Logon ko bohot zyada doctors nahi milte the"],[13.04,15.88,"aur kai baar mareez meelon ka safar kar ke aate the."],[16.22,18.56,"Doctor Naila ne kabhi shikayat nahi ki."],[18.56,20.78,"Woh raat ko bhi bulawe par chali jaati thi."],[20.78,22.68,"Ek saal bhaari baarish mein"],[22.68,23.86,"gaon ka raasta band ho gaya."],[23.86,26.06,"Kuch bachche bukhar mein mubtala the."],[26.06,28.66,"Doctor Naila ne poora hafta clinic mein guzara"],[28.66,30.46,"aur kisi ko bhi wapas nahi bheja."],[30.46,32.22,"Un ke haath thak gaye the"],[32.22,33.58,"lekin woh rukti nahi thi."],[33.58,36.86,"Jab baarish ruki aur bachche sehatmand ho gaye,"],[36.86,39.38,"to gaon ki aurat ne aankhon mein aansu le kar kaha,"],[39.38,41.8,"Aap ne hamara bachcha bacha liya."],[41.8,43.78,"Doctor Naila ne kaha,"],[43.78,45.68,"Mera kaam sirf dawai dena nahi"],[45.68,48.32,"balke har insaan ki qadr karna hai."],[48.32,51.06,"Sabaq yeh hai ke asli kamyabi paise se nahi,"],[51.06,53.88,"balke doosron ki zindagi mein farq daalne se milti hai."],[53.88,55.82,"Jo kaam aap dil se karte hain,"],[55.82,58.28,"woh aap ki izzat ka sab se roshan nishan hota hai."]],"visuals":{"primary":"kahani/footage/story-30/5406021-hd_1920_1080_25fps.mp4","assets":[{"file":"5406021-hd_1920_1080_25fps.mp4","url":"https://www.pexels.com/video/female-doctor-writing-prescription-5406021/","trim":"Use only source 0–8 seconds: hands writing. Later source shows face and is excluded."},{"file":"5406019-hd_1080_1920_25fps.mp4","url":"https://www.pexels.com/video/video-of-a-doctor-s-table-5406019/","motion":"Static stock composition, gentle animated zoom."},{"file":"kahani/footage/story-28/17423719_1080_1920_30fps.mp4","url":"https://www.pexels.com/video/serene-night-streetlight-illuminating-trees-40791745/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative medical desk, writing hands and rainy streetlamp, not actual Doctor Naila. Face section excluded by source trim. All stock audio removed; existing source bed retained, no music added."}};D=round(spec['source_end']-spec['source_start'],3)
def ff(*a):subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2',*map(str,a)],check=True)
def cap(a):return subprocess.run(a,check=True,capture_output=True,text=True)
NL=chr(10);BS=chr(92)
def tm(t,ass=False):
    h=int(t//3600);m=int(t//60)%60;s=t%60
    return f'{h}:{m:02d}:{s:05.2f}' if ass else f'{h:02d}:{m:02d}:{int(s):02d},{round((s%1)*1000):03d}'
header='[Script Info]'+NL+'ScriptType: v4.00+'+NL+'PlayResX: 1080'+NL+'PlayResY: 1920'+NL+'[V4+ Styles]'+NL+'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding'+NL+'Style: Default,DejaVu Sans,60,&H00FFFFFF,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,2,95,95,480,1'+NL+'Style: Title,DejaVu Sans,74,&H0077C2E7,&H0077C2E7,&H00141414,&H90000000,-1,0,0,0,100,100,0,0,1,4,1,5,95,95,0,1'+NL+'[Events]'+NL+'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'+NL
lines=[];srt=[]
for i,(a,b,txt) in enumerate(spec['phrases'],1):
    wrapped=textwrap.wrap(txt,30);tag='{'+BS+'kf'+str(max(1,round((b-a)*100)))+'}'
    lines.append(f'Dialogue: 1,{tm(a,True)},{tm(b,True)},Default,,0,0,0,,'+tag+(BS+'N').join(wrapped))
    srt.append(str(i)+NL+tm(a)+' --> '+tm(b)+NL+txt+NL)
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,DOCTOR NAILA:'+BS+'NKHIDMAT KI ROSHNI',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-30.ass';ass.write_text(header+NL.join(lines));(root/'captions-30.srt').write_text(NL.join(srt));(root/'transcription-30.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-30.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-30/5406019-hd_1080_1920_25fps.mp4','kahani/footage/story-28/17423719_1080_1920_30fps.mp4']
sequence=[0,1,0,1,0,0,2,2,0,0,0,1,0,0,1,0,1,0,1]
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
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=30:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=30:x=(w-tw)/2:y=300:enable='lt(t,4)',ass=kahani/captions-30.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','3000k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-30.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','130k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-30.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-30';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',27),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-30-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-30.json').write_text(json.dumps({'story':30,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2625.5,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'30-start-check.mp3')
ff('-ss',2684.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'30-end-check.mp3')
