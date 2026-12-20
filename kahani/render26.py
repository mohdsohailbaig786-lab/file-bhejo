import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache26'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec={"story":26,"title":"Yusuf: zimmedari aur bharosa","source_start":2388.47,"source_end":2447.15,"phrases":[[0,3.1,"Aur ek kahani Yusuf ki jo ek bus driver tha."],[3.1,5.02,"Woh har subah kaam par jane se pehle"],[5.02,7.5,"bus ko ek khas tarah se check karta tha."],[7.5,9.82,"Tyres dekhta, brakes ko parakhta"],[9.82,11.66,"aur engine ki awaaz sunta."],[11.66,14.6,"Us ke sathi kehte the yaar itna waqt kyun lagate ho?"],[14.6,15.94,"Bus to pehle hi chal rahi hai."],[15.94,18,"Yusuf sirf muskurata aur kehta"],[18,20.06,"jab kaam ki buniyad pakki ho"],[20.06,22.32,"to safar mein darr nahi lagta."],[22.32,24.7,"Ek din shehar ke ek bare mor par"],[24.7,25.98,"achanak barish ho gayi."],[25.98,27.6,"Sab gariyan phisal rahi thi."],[27.6,30.56,"Lekin Yusuf ki bus mein koi masla nahi tha."],[30.56,33.8,"Kyunke us ne hafte bhar ki chhoti chhoti cheezon ka dhyan rakha tha."],[33.8,36.94,"Us ne safar ko mehfooz aur aaram se mukammal kiya."],[36.94,38.24,"Musafiron ne ek doosre se kaha"],[38.24,41.44,"is driver par bharosa kiya ja sakta hai."],[41.44,43.84,"Yusuf ki aadat ne use izzat aur bharosa diya."],[43.84,46.68,"Aage chal kar company ne use training ke kaam par bhi rakh liya"],[46.68,48.78,"taake woh naye driver sikhaye."],[48.78,51.06,"Sabaq yeh hai ke discipline aur"],[51.06,53.64,"chhoti chhoti aadatein hi aap ki pehchan banati hain."],[53.64,56.66,"Jo log roz ka kaam poora dhyan se karte hain"],[56.66,58.68,"woh mushkil waqt mein bhi bharosemand rehte hain."]],"visuals":{"primary":"kahani/footage/story-26/story-26-bus.mp4","assets":[{"file":"story-26-bus.mp4","url":"https://www.pexels.com/video/a-man-driving-a-bus-on-the-highway-18693520/"},{"file":"story-26-tyre.mp4","url":"https://www.pexels.com/video/person-put-air-into-the-car-tire-8316564/"},{"file":"../story-25/story-25-rain.mp4","url":"https://www.pexels.com/video/close-up-of-raindrops-on-glass-12742709/"}],"license":"Pexels License https://www.pexels.com/license/","note":"Illustrative bus road POV (cropped to exclude steering-wheel brand), car tyre maintenance (early seconds avoid glove brand), and rainy window. Not actual Yusuf or his bus. No faces or religious figures. All stock audio removed. Preserve source narration and any existing bed; no music added."}};D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,YUSUF:'+BS+'NZIMMEDARI AUR'+BS+'NBHAROSA',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-26.ass';ass.write_text(header+NL.join(lines));(root/'captions-26.srt').write_text(NL.join(srt));(root/'transcription-26.txt').write_text(' '.join(x[2] for x in spec['phrases']))

source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
(root/'edit-26.json').write_text(json.dumps(spec,indent=2))
clips=[]
files=[spec['visuals']['primary'],'kahani/footage/story-26/story-26-tyre.mp4','kahani/footage/story-25/story-25-rain.mp4']
sequence=[0,1,1,1,0,0,0,2,2,1,0,0,0,0,1,0,0,1,0]
for i,n in enumerate(sequence):
 clip=cache/f'scene{i}.mp4'
 vf="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
 if n==0:vf='crop=606:1078:230:0,scale=1080:1920,setsar=1,fps=30,format=yuv420p'
 else:vf+=',scale=1120:1990,crop=1080:1920:x=20:y=35'
 ff('-ss',(i%3)*2,'-stream_loop',-1,'-i',files[n],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
graph=[];prev='0:v'
for i in range(1,len(clips)):
 graph.append(f'[{prev}][{i}:v]xfade=transition=fade:duration=0.4:offset={i*3.2}[v{i}]');prev=f'v{i}'
bg=cache/'background.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map',f'[{prev}]','-t',D,'-c:v','libx264','-preset','fast','-crf',23,bg)
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=260:enable='lt(t,4)',ass=kahani/captions-26.ass"
base=cache/'base.mp4'
ff('-i',bg,'-i',audio,'-map','0:v','-map','1:a','-vf',vf,'-t',D,'-af','acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3','-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-r',30,'-pix_fmt','yuv420p','-c:a','pcm_s16le',cache/'base.mkv')
base=cache/'base.mkv'
def measure(path):
 r=cap(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'])
 return json.loads(re.findall(r'{[^{}]+}',r.stderr)[-1])
m=measure(base)
norm=f"loudnorm=I=-14:TP=-2:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.79:level=false:attack=5:release=50,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03"
target=out/'kahani-short-26.mp4'
ff('-i',base,'-c:v','copy','-af',norm,'-c:a','aac','-b:a','128k','-ar',48000,'-t',D,'-movflags','+faststart',target)
(root/'loudness-26.json').write_text(json.dumps(measure(target),indent=2))
frames=out/'review-26';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',26),('middle-2',43),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-26-cover.png')
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
(root/'export-26.json').write_text(json.dumps({'story':26,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and boundary verification','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000

bd=root/'boundary-review';bd.mkdir(exist_ok=True)
ff('-ss',2387.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'26-start-check.mp3')
ff('-ss',2446.0,'-i',source,'-t',4,'-c:a','libmp3lame','-b:a','96k',bd/'26-end-check.mp3')
