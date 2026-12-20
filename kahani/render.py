import argparse,json,math,pathlib,re,subprocess,textwrap
from PIL import Image
P=pathlib.Path
ROOT=P('kahani'); CACHE=ROOT/'cache'; CACHE.mkdir(exist_ok=True)
def cmd(a):
    subprocess.run(a,check=True)
def capture(a):
    return subprocess.run(a,check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
def ff(*a):
    cmd(['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','2',*map(str,a)])
def ass_time(s):
    n=round(s*100); return f'{n//360000}:{n//6000%60:02d}:{n//100%60:02d}.{n%100:02d}'
def srt_time(s):
    n=round(s*1000); return f'{n//3600000:02d}:{n//60000%60:02d}:{n//1000%60:02d},{n%1000:03d}'
def bg(width,height):
    out=CACHE/f'background-{width}x{height}.mp4'
    if out.exists(): return out
    atlas=Image.open(ROOT/'assets'/'Kahani original symbolic scene atlas.png').convert('RGB')
    clips=[]
    for i in range(4):
        tile=CACHE/f'art-{i}.png'; atlas.crop(((i%2)*1024,(i//2)*1024,(i%2+1)*1024,(i//2+1)*1024)).save(tile)
        clip=CACHE/f'scene-{width}-{i}.mp4'
        vf=f"scale={width*2}:{height*2}:force_original_aspect_ratio=increase,crop={width*2}:{height*2},zoompan=z='1.03+on*0.00045':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=108:s={width}x{height}:fps=30,setsar=1,format=yuv420p"
        ff('-i',tile,'-vf',vf,'-frames:v',108,'-c:v','libx264','-preset','fast','-crf',23,clip)
        clips.append(clip)
    inputs=[]
    for c in clips+[clips[0]]: inputs+=['-i',c]
    filt="[0:v][1:v]xfade=transition=fade:duration=0.6:offset=3[a];[a][2:v]xfade=transition=fade:duration=0.6:offset=6[b];[b][3:v]xfade=transition=fade:duration=0.6:offset=9[c];[c][4:v]xfade=transition=fade:duration=0.6:offset=12,trim=start=0.6:end=12.6,setpts=PTS-STARTPTS,format=yuv420p[v]"
    ff(*inputs,'-filter_complex_threads',1,'-filter_complex',filt,'-map','[v]','-an','-c:v','libx264','-preset','fast','-crf',23,out)
    return out
def render(e):
    no=e['number']; stem=f'{no:02d}'; start=e['start']; duration=e['end']-start
    vertical=duration<180; width,height=(1080,1920) if vertical else (1920,1080)
    folder=P('shorts' if vertical else 'videos'); folder.mkdir(exist_ok=True)
    name=f"kahani-{'short' if vertical else 'video'}-{stem}"; out=folder/(name+'.mp4')
    source=json.load(open(ROOT/'source-captions'/f'{stem}.json'))
    assert len(source)==len(e['roman_words'])==e['source_word_count'], 'Caption mapping changed'
    words=e.get('prepend',[])+[dict(start=w['start'],end=w['end'],text=t) for w,t in zip(source,e['roman_words']) if t]+e.get('append',[])+e.get('insert',[])
    words.sort(key=lambda w:w['start'])
    words=[dict(s=max(0,w['start']-start),e=min(duration,w['end']-start),t=w['text']) for w in words if w['start']<e['end'] and w['end']>start]
    groups=[]; group=[]
    for w in words:
        if group and (len(' '.join(x['t'] for x in group))+len(w['t'])>27 or w['e']-group[0]['s']>2.5):
            groups.append(group);group=[]
        group.append(w)
    if group:groups.append(group)
    capsize=64 if vertical else 56; capy=1370 if vertical else 900; cx=width//2
    styles=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,DejaVu Sans,{capsize},&H0092CDE9,&H00FFFFFF,&H00100C08,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,5,135,135,0,1
Style: Title,DejaVu Sans,82,&H0092CDE9,&H00FFFFFF,&H00100C08,&H80000000,-1,0,0,0,100,100,0,0,1,3,2,5,120,120,0,1
Style: Brand,DejaVu Sans,30,&H00E1E9EB,&H00FFFFFF,&H00100C08,&H80000000,0,0,0,0,100,100,1,0,1,2,1,5,100,100,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events=[]; srt=[]
    def event(s,en,style,text,layer=1):
        events.append(f'Dialogue: {layer},{ass_time(s)},{ass_time(en)},{style},,0,0,0,,{text}')
    event(0,duration,'Brand',r'{\an8\pos('+str(cx)+','+('135' if vertical else '65')+r')}Fikr_e_Akhirat_77',0)
    title=r'\N'.join(e['title_lines'])
    event(0,1.8,'Title',r'{\fad(120,250)\pos('+str(cx)+','+('840' if vertical else '440')+r')}'+title,2)
    event(duration-2.7,duration,'Title',r'{\fad(250,100)\fs44\pos('+str(cx)+','+('830' if vertical else '420')+r')}Fikr_e_Akhirat_77\N{\fs64}Subscribe karo',2)
    for i,grp in enumerate(groups):
        s=grp[0]['s']; en=min(duration,max(grp[-1]['e'],groups[i+1][0]['s'] if i+1<len(groups) else duration))
        parts=[]
        for j,w in enumerate(grp):
            nxt=grp[j+1]['s'] if j+1<len(grp) else en
            parts.append(r'{\k'+str(max(1,round((nxt-w['s'])*100)))+'}'+w['t'])
        event(s,en,'Caption',r'{\pos('+str(cx)+','+str(capy)+')}'+' '.join(parts))
        plain=' '.join(w['t'] for w in grp)
        srt.append(f'{i+1}\n{srt_time(s)} --> {srt_time(en)}\n{plain}\n')
    ass=ROOT/f'captions-{stem}.ass'; ass.write_text(styles+'\n'.join(events)+'\n')
    (ROOT/f'captions-{stem}.srt').write_text('\n'.join(srt))
    (ROOT/f'transcription-{stem}.txt').write_text(' '.join(w['t'] for w in words)+'\n')
    wav=CACHE/f'audio-{stem}.wav'
    decoded=CACHE/'source-complete.wav'
    if not decoded.exists(): ff('-i','uploads/me.mp3','-ac',1,'-ar',48000,decoded)
    ff('-ss',start,'-i',decoded,'-t',duration,wav)
    if no==5:
        boundary=ROOT/'review'/'boundary-05-06.mp3'; boundary.parent.mkdir(exist_ok=True)
        ff('-ss',578,'-i',decoded,'-t',18,'-c:a','libmp3lame','-b:a','64k',boundary)
    measure=capture(['ffmpeg','-hide_banner','-i',str(wav),'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'])
    level=json.loads(re.findall(r'\{[^{}]+\}',measure.stderr)[-1])
    norm=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={level['input_i']}:measured_TP={level['input_tp']}:measured_LRA={level['input_lra']}:measured_thresh={level['input_thresh']}:offset={level['target_offset']}:linear=true,afade=t=in:st=0:d=0.02,afade=t=out:st={duration-0.04}:d=0.04"
    background=bg(width,height)
    vf=f"eq=saturation=0.85:contrast=1.03:brightness=-0.01,vignette=PI/5,drawbox=x=0:y={capy-120}:w=iw:h=250:color=black@0.20:t=fill,ass={ass}"
    ff('-stream_loop',-1,'-i',background,'-i',wav,'-map','0:v:0','-map','1:a:0','-t',duration,'-vf',vf,'-af',norm,'-r',30,'-c:v','libx264','-preset','fast','-crf',23,'-maxrate','550k','-bufsize','1100k','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar',48000,'-movflags','+faststart',out)
    probe=json.loads(capture(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(out)]).stdout)
    assert out.stat().st_size<100_000_000, 'Use Release rather than committing a file over 100 MB'
    assert abs(float(probe['format']['duration'])-duration)<0.08
    report=dict(number=no,title=e['title'],source_start=start,source_end=e['end'],story_seconds=duration,format='9:16 Short' if vertical else '16:9 long',output=str(out),bytes=out.stat().st_size,width=width,height=height,audio_measurement=level,export=probe,verification='PENDING full watch-through; not claimed finished')
    (ROOT/f'export-{stem}.json').write_text(json.dumps(report,indent=2))
    (ROOT/f'scene-plan-{stem}.md').write_text('# Visual plan\n\nOriginal four-panel symbolic artwork: kahani/assets/Kahani original symbolic scene atlas.png. Created for this task; no third-party stock or stock license. No people or religious figures.\n\n0 to end: moon/mountains, dawn/birds, moon/sea, mosque/crescent in repeating three-second scenes, slow Ken Burns zoom and 0.6-second crossfades. Dark teal/gold, vignette. First 1.8 seconds: title overlay; last 2.7 seconds: channel/Subscribe karo overlay. All narration retained underneath cards, captions remain inside safe area.\n\nAudio is only the selected original narration track, with two-pass loudness normalization and 20/40 ms edge fades. No music or ambience added. Any bed already in the source is retained.\n')
    print(json.dumps({k:report[k] for k in ['number','output','bytes','story_seconds','verification']}),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--first',type=int,default=1);a.add_argument('--last',type=int,default=1);args=a.parse_args()
    edits=json.load(open(ROOT/'edits.json'))
    for n in range(args.first,args.last+1):
        entry=next((e for e in edits if e['number']==n),None)
        if entry is None: raise ValueError(f'No reviewed captions for story {n}; refusing guessed captions')
        render(entry)
