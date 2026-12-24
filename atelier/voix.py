"""Pose une voix off sur un épisode. Usage : python3 voix.py script.json DOSSIER_VOIX video.mp4 sortie.mp4
DOSSIER_VOIX contient une prise par phrase, dans l'ordre : 01.mp3, 02.mp3... (mp3, m4a ou wav).
Chaque prise démarre sur sa scène, est légèrement accélérée si elle déborde, et la musique baisse dessous."""
import sys,json,subprocess,glob,os
S,D,V,O=sys.argv[1:5];L=json.load(open(S));F=sorted(glob.glob(os.path.join(D,'[0-9][0-9].*')))
assert len(F)==len(L),f'{len(F)} prises pour {len(L)} phrases'
SIL='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
def dur(f):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af',SIL,'-ar','44100','-ac','1',f+'.net.wav'],check=True)
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.net.wav'],capture_output=True,text=True,check=True).stdout)
cmd=['ffmpeg','-y','-loglevel','error','-i',V];fl=[];ok=True
for i,((a,b,t),f) in enumerate(zip(L,F)):
    d=dur(f);k=max(1,d/(b-a));print(f'{i+1:02d}  {d:5.2f}s pour {b-a:4.1f}s  vitesse x{k:.2f}'+('  TROP LONG, raccourcir la phrase' if k>1.18 else ''));ok&=k<=1.18
    cmd+=['-i',f+'.net.wav'];fl.append(f'[{i+1}:a]atempo={k:.4f},adelay={int(a*1000)}:all=1[v{i}]')
n=len(L)
fl.append(''.join(f'[v{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0:duration=longest,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-15:TP=-2:LRA=7,aresample=44100,apad,asplit[vx][sc]')
fl.append('[0:a]volume=0.62[mu];[mu][sc]sidechaincompress=threshold=0.03:ratio=7:attack=20:release=350[du];[du][vx]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100[out]')
subprocess.run(cmd+['-filter_complex',';'.join(fl),'-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',O],check=True)
for f in F:os.remove(f+'.net.wav')
print('ok' if ok else 'à revoir')
