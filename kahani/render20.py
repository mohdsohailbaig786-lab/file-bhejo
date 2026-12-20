import pathlib,subprocess,json,re,textwrap
from PIL import Image,ImageDraw
P=pathlib.Path
root=P('kahani'); out=P('shorts'); cache=root/'cache20'
out.mkdir(exist_ok=True);cache.mkdir(exist_ok=True)
spec=json.loads((root/'edit-20.json').read_text());D=round(spec['source_end']-spec['source_start'],3)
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
lines += ['Dialogue: 2,0:00:00.00,0:00:01.80,Title,,0,0,0,,SAEED KI'+BS+'NIMANDARI',f'Dialogue: 2,{tm(D-2.7,True)},{tm(D,True)},Title,,0,0,0,,Fikr_e_Akhirat_77'+BS+'NSubscribe karo']
ass=root/'captions-20.ass';ass.write_text(header+NL.join(lines));(root/'captions-20.srt').write_text(NL.join(srt));(root/'transcription-20.txt').write_text(' '.join(x[2] for x in spec['phrases']))
source=cache/'source.wav';ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,source)
audio=cache/'audio.wav';ff('-ss',spec['source_start'],'-i',source,'-t',D,audio)
clips=[]
for i,ss in enumerate([0,3.2,6.4,9.6]):
    clip=cache/f'shop{i}.mp4';vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p'
    ff('-ss',ss,'-i',spec['visuals']['primary'],'-t',3.6,'-an','-vf',vf,'-c:v','libx264','-preset','fast','-crf',23,clip);clips.append(clip)
args=[]
for c in clips:args+=['-i',c]
bg=cache/'shop.mp4'
fc='[0:v][1:v]xfade=transition=fade:duration=0.4:offset=3.2[a];[a][2:v]xfade=transition=fade:duration=0.4:offset=6.4[b];[b][3:v]xfade=transition=fade:duration=0.4:offset=9.6,format=yuv420p[v]'
ff(*args,'-filter_complex_threads',1,'-filter_complex',fc,'-map','[v]','-c:v','libx264','-preset','fast','-crf',23,bg)
im=Image.new('RGB',(1080,1920),(5,35,42));d=ImageDraw.Draw(im);gold=(230,194,119)
for i in range(3):
    x=180+i*70;y=650+i*130
    d.rounded_rectangle((x,y,x+540,y+280),radius=24,fill=(12,63,67),outline=gold,width=12)
    d.ellipse((x+210,y+70,x+330,y+210),outline=gold,width=10)
    d.line((x+55,y+70,x+160,y+70),fill=gold,width=8);d.line((x+380,y+210,x+485,y+210),fill=gold,width=8)
pic=cache/'notes.png';im.save(pic);art=cache/'notes.mp4'
ff('-i',pic,'-vf',"scale=2160:3840,zoompan=z='1.02+on*0.0003':d=110:s=1080x1920:fps=30,setsar=1,format=yuv420p",'-t',3.6,'-an','-c:v','libx264','-preset','fast','-crf',23,art)
args=['-stream_loop',-1,'-i',bg,'-i',audio];graph=[];previous='0:v'
for idx,begin in enumerate([13.9,20.04,27.34,42.0],2):
    args+=['-i',art];graph.append(f'[{idx}:v]format=yuva420p,fade=t=in:st=0:d=0.2:alpha=1,fade=t=out:st=3.4:d=0.2:alpha=1,setpts=PTS-STARTPTS+{begin}/TB[x{idx}]')
    graph.append(f'[{previous}][x{idx}]overlay=eof_action=pass:enable=between(t'+BS+f',{begin}'+BS+f',{begin+3.6})[m{idx}]');previous=f'm{idx}'
vf="colorbalance=rs=-0.03:gs=0.015:bs=0.035:rh=0.035:gh=0.02:bh=-0.02,eq=saturation=0.88:contrast=1.04,vignette=PI/5,drawtext=text='Fikr_e_Akhirat_77':fontcolor=white:fontsize=28:x=(w-tw)/2:y=140,drawtext=text='Manazir tamseeli hain':fontcolor=white:fontsize=28:x=(w-tw)/2:y=230:enable='lt(t,4)',ass=kahani/captions-20.ass"
graph.append(f'[{previous}]'+vf+'[final]')
norm=f'acompressor=threshold=0.06:ratio=4:attack=10:release=180:makeup=3,loudnorm=I=-14:TP=-1.8:LRA=7:linear=false,afade=t=in:d=0.02,afade=t=out:st={D-0.03}:d=0.03'
target=out/'kahani-short-20.mp4'
ff(*args,'-filter_complex_threads',1,'-filter_complex',';'.join(graph),'-map','[final]','-map','1:a','-t',D,'-af',norm,'-r',30,'-c:v','libx264','-preset','fast','-crf',23,'-maxrate','1400k','-bufsize','2800k','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar',48000,'-movflags','+faststart',target)
probe=json.loads(cap(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(target)]).stdout)
audit=cap(['ffmpeg','-hide_banner','-i',str(target),'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'])
(root/'loudness-20.json').write_text(json.dumps(json.loads(re.findall(r'{[^{}]+}',audit.stderr)[-1]),indent=2))
frames=out/'review-20';frames.mkdir(exist_ok=True)
for name,t in [('title',0.8),('middle-1',22),('middle-2',46),('end',D-1)]:ff('-ss',t,'-i',target,'-frames:v',1,frames/(name+'.png'))
ff('-ss',0.8,'-i',target,'-frames:v',1,out/'kahani-short-20-cover.png')
(root/'export-20.json').write_text(json.dumps({'story':20,'seconds':D,'bytes':target.stat().st_size,'probe':probe,'verification':'PENDING full watch and final boundary check','visuals':spec['visuals']},indent=2))
assert target.stat().st_size<16000000
