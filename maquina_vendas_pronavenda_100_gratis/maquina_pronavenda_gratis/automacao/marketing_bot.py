#!/usr/bin/env python3
"""Cria 30 videos verticais com roteiros prontos, SEM APIs PAGAS.
Uso: python automacao/marketing_bot.py --dia 1 | --diario | --todos
Narra com eSpeak offline ou Piper local quando instalado; sem exigencia de chave.
"""
from __future__ import annotations
import argparse, json, os, re, subprocess, sys, textwrap, shutil
from datetime import date,datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
FONT_BOLD_CANDIDATES=[
    Path('/usr/share/fonts/opentype/inter/Inter-Bold.otf'),
    Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
    Path('C:/Windows/Fonts/arialbd.ttf')]
FONT_REGULAR_CANDIDATES=[
    Path('/usr/share/fonts/opentype/inter/Inter-Regular.otf'),
    Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),
    Path('C:/Windows/Fonts/arial.ttf')]

def load_env(path:Path):
    if not path.is_file(): return
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.lstrip().startswith('#') or '=' not in line: continue
        key,value=line.split('=',1)
        os.environ.setdefault(key.strip(),value.strip().strip('"').strip("'"))

def font(bold:bool,size:int):
    for p in (FONT_BOLD_CANDIDATES if bold else FONT_REGULAR_CANDIDATES):
        if p.is_file(): return ImageFont.truetype(str(p),size)
    return ImageFont.load_default(size=size)

def day_of_cycle():
    start=date.fromisoformat(os.getenv('START_DATE','2027-01-01'))
    today=datetime.now(ZoneInfo('America/Fortaleza')).date()
    return max(1,((today-start).days%30)+1)

def load_seed():
    return json.loads((ROOT/'conteudos'/'roteiros_30_dias.json').read_text(encoding='utf-8'))

RESTRICTED_PATTERNS=[
    r'ganho(s)? garantid',r'renda garantid',r'venda(s)? garantid',
    r'fa[cç]a (\d+ ?k|mil|\d+ reais) em',r'fique rico',r'sem esfor[cç]o',
    r'compra hoje ou perde',r'\b100% garantid',r'\bR\$\s?\d+',
]

def safety_check(content:dict):
    needed=('title','hook','narration','scenes','caption')
    if any(not content.get(x) for x in needed): raise ValueError('Roteiro incompleto.')
    scenes=content['scenes']
    if not isinstance(scenes,list) or not 4<=len(scenes)<=6: raise ValueError('Requer 4 a 6 cenas.')
    for scene in scenes:
        if not scene.get('headline') or not scene.get('body'): raise ValueError('Cena sem texto.')
        if len(scene['headline'])>75 or len(scene['body'])>135: raise ValueError('Texto excede limite da tela.')
    joined=' '.join([content['title'],content['hook'],content['narration'],content['caption']]+[v for s in scenes for v in s.values()])
    for p in RESTRICTED_PATTERNS:
        if re.search(p,joined,re.I): raise ValueError('Possivel promessa financeira indevida: '+p)
    if not re.search(r'afiliad', content['caption'],re.I):
        raise ValueError('Legenda deve declarar relacao de afiliado.')
    return content

def generate_background(w,h,idx,total,content,day):
    img=Image.new('RGB',(w,h)); d=ImageDraw.Draw(img)
    for y in range(h):
        t=y/max(1,h)
        r=int(10+9*t+idx*2);g=int(16+18*t+idx*2);b=int(19+12*t)
        d.line((0,y,w,y),fill=(r,g,b))
    scale=w/720
    # Abstract orbital background, no unlicensed photos or claims.
    rad=int(320*scale);cx=int(570*scale);cy=int(255*scale)
    for radius in [rad,int(rad*.77),int(rad*.52)]:
        d.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),outline=(48+idx*4,78+idx*4,58),width=max(2,int(2*scale)))
    d.ellipse((int(485*scale),int(180*scale),int(570*scale),int(265*scale)),fill=(75,118,68))
    d.line([(int(65*scale),int(185*scale)),(int(660*scale),int(185*scale))],fill=(47,62,58),width=max(1,int(scale)))
    d.rounded_rectangle((int(55*scale),int(70*scale),int(112*scale),int(127*scale)),radius=int(14*scale),outline=(194,239,121),width=max(2,int(3*scale)))
    d.text((int(70*scale),int(76*scale)),'↗',font=font(True,int(37*scale)),fill=(194,239,121))
    d.text((int(129*scale),int(79*scale)),'rota',font=font(True,int(32*scale)),fill=(244,246,241))
    d.text((int(196*scale),int(79*scale)),'digital.',font=font(True,int(32*scale)),fill=(194,239,121))
    scene=content['scenes'][idx]
    category=f'{day:02d} / {idx+1:02d}  •  {total:02d} CENAS'
    d.text((int(63*scale),int(216*scale)),category,font=font(True,int(18*scale)),fill=(174,211,161))
    big=scene['headline'].strip()
    # Wrap based on measured actual width.
    big_font=font(True,int(67*scale));max_width=int(600*scale)
    words=big.split();lines=[];line=''
    for word in words:
        proposal=(line+' '+word).strip()
        if d.textbbox((0,0),proposal,font=big_font)[2] <= max_width: line=proposal
        else:
            if line:lines.append(line)
            line=word
    if line:lines.append(line)
    if len(lines)>4:
        big_font=font(True,int(52*scale));lines=textwrap.wrap(big,width=18)
    ty=int(350*scale)
    for ln in lines:
        d.text((int(63*scale),ty),ln,font=big_font,fill=(243,247,243),stroke_width=0)
        ty+=int(82*scale)
    by=max(ty+int(30*scale),int(690*scale))
    body=scene['body'].strip()
    small=font(False,int(29*scale))
    lines=[];line=''
    for word in body.split():
        p=(line+' '+word).strip()
        if d.textbbox((0,0),p,font=small)[2]<int(580*scale):line=p
        else:
            if line:lines.append(line)
            line=word
    if line: lines.append(line)
    for ln in lines[:5]:
        d.text((int(65*scale),by),ln,font=small,fill=(184,201,189))
        by+=int(43*scale)
    # footer: CTA and disclosure.
    foot_y=int(1060*scale)
    d.line((int(65*scale),foot_y,int(655*scale),foot_y),fill=(72,94,77),width=max(1,int(2*scale)))
    footer='LINK NA BIO  ↗' if idx==total-1 else 'APRENDA ANTES DE DECIDIR'
    d.text((int(65*scale),foot_y+int(35*scale)),footer,font=font(True,int(21*scale)),fill=(194,239,121))
    d.text((int(65*scale),int(1183*scale)),'DIVULGACAO COM LINK DE AFILIADO  •  SEM PROMESSA DE GANHOS',
           font=font(False,int(13*scale)),fill=(145,167,150))
    for n in range(total):
        d.rounded_rectangle((int((66+n*121)*scale),int(1235*scale),int((166+n*121)*scale),int(1243*scale)),
            radius=max(2,int(4*scale)),fill=(194,239,121) if n<=idx else (65,78,72))
    return img

def ffprobe_duration(path:Path):
    result=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)],capture_output=True,text=True,check=True)
    return float(result.stdout.strip())

def create_voice(content:dict, audio:Path):
    """TTS local gratis. Piper e opcional (melhor voz); eSpeak e fallback offline."""
    mode=os.getenv('VOICE_ENGINE','auto').lower().strip()
    if mode in ('none','off','false'): return None
    text=content['narration'].strip()
    if not text: return None
    if mode in ('auto','piper') and shutil.which('piper'):
        model=os.getenv('PIPER_MODEL','pt_BR-faber-medium')
        try:
            subprocess.run(['piper','--model',model,'--output_file',str(audio)],
                           input=text+'\n',text=True,check=True,capture_output=True,timeout=210)
            if audio.is_file() and audio.stat().st_size>500:return audio
        except (subprocess.SubprocessError,OSError) as exc:
            print('Piper indisponivel, seguindo com voz espeak local:',str(exc)[:200],file=sys.stderr)
            if mode=='piper':raise
    engine=shutil.which('espeak-ng') or shutil.which('espeak')
    if not engine:
        print('Sem narrador instalado. Instale espeak-ng ou piper. Video sem audio.',file=sys.stderr)
        return None
    txt=audio.with_suffix('.txt')
    txt.write_text(text,encoding='utf-8')
    try:
        subprocess.run([engine,'-v','pt-br','-s',os.getenv('ESPEAK_SPEED','150'),'-w',str(audio),'-f',str(txt)],
                       check=True,capture_output=True,timeout=120)
    finally:
        txt.unlink(missing_ok=True)
    if not audio.is_file() or audio.stat().st_size<500:raise RuntimeError('Falhou a geracao da narracao.')
    return audio

def render_video(content:dict,output:Path):
    w=int(os.getenv('VIDEO_WIDTH','720'));h=int(os.getenv('VIDEO_HEIGHT','1280'))
    if w<360 or h<640 or abs(w/h-9/16)>.015:
        raise ValueError('VIDEO_WIDTH/HEIGHT devem ter proporcao proxima de 9:16 e resolucao suficiente.')
    frames=output.parent/'frames';frames.mkdir(parents=True,exist_ok=True)
    scenes=content['scenes']
    day=int(content['dia'])
    for idx in range(len(scenes)):
        generate_background(w,h,idx,len(scenes),content,day).save(frames/f'scene_{idx+1:02d}.png',optimize=True)
    voice=output.parent/'narracao.wav'
    audio=create_voice(content,voice)
    duration=(max(23.,ffprobe_duration(audio)+1.0) if audio else 25.)
    per=duration/len(scenes)
    lines=[]
    for idx in range(len(scenes)):
        frame=frames/f'scene_{idx+1:02d}.png'
        lines+=[f"file '{frame.name}'", f'duration {per:.3f}']
    lines.append(f"file 'scene_{len(scenes):02d}.png'")
    # concat path needs to be in same directory as images
    concat=(frames/'slides.txt');concat.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(concat)]
    if audio:cmd+=['-i',str(audio)]
    else:cmd+=['-f','lavfi','-i','anullsrc=channel_layout=stereo:sample_rate=48000']
    cmd+=['-c:v','libx264','-preset','ultrafast','-crf','29','-pix_fmt','yuv420p',
          '-vf','fps=24','-c:a','aac','-b:a','96k','-ar','48000','-shortest',
          '-movflags','+faststart','-t',f'{duration:.3f}',str(output)]
    subprocess.run(cmd,check=True)
    return {'video':str(output),'has_narracao':bool(audio),'duration_seconds':round(ffprobe_duration(output),1)}

def render_day(day, seeds):
    content=safety_check(seeds[day-1])
    folder=ROOT/'saida'/f'dia_{day:02d}'
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'roteiro.json').write_text(json.dumps(content,ensure_ascii=False,indent=2),encoding='utf-8')
    (folder/'legenda.txt').write_text(content['caption'],encoding='utf-8')
    rendered=render_video(content,folder/f'dia_{day:02d}.mp4')
    result={'dia':day,'titulo':content['title'],'video':rendered,'publicado':False,
            'aviso':'Video gerado; publicacao depende de agendamento ou integracao autorizada.'}
    (folder/'resultado.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
    return result

def main():
    load_env(ROOT/'automacao'/'.env')
    parser=argparse.ArgumentParser(description='Gerador 100% sem API paga: 30 roteiros, videos e voz local')
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--dia',type=int,help='Dia do calendario (1-30)')
    group.add_argument('--diario',action='store_true',help='Roda dia baseado em START_DATE (ciclo de 30 dias)')
    group.add_argument('--todos',action='store_true',help='Cria os 30 videos para agendamento em lote')
    args=parser.parse_args()
    days=list(range(1,31)) if args.todos else [day_of_cycle() if args.diario else args.dia]
    if any(not 1<=day<=30 for day in days):raise SystemExit('Dia precisa ser entre 1 e 30.')
    seeds=load_seed()
    if len(seeds)!=30:raise RuntimeError('Esperava exatamente 30 roteiros prontos.')
    for day in days: render_day(day,seeds)

if __name__=='__main__':main()
