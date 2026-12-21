import math as m,wave,random,argparse
from array import array
import sys
rate=44100
def write(path,samples):
    buf=array('h',(round(30000*v) for v in samples))
    if sys.byteorder!='little':buf.byteswap()
    with open(path,'xb') as f,wave.open(f,'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(buf.tobytes())
p=argparse.ArgumentParser()
p.add_argument('file')
p.add_argument('--bpm',type=int,default=120)
p.add_argument('--key',type=int,default=0,help='transpose by semitones')
a=p.parse_args()
if not 60<=a.bpm<=190 or abs(a.key)>12:p.error('use 60..190 bpm and -12..12 semitones')
def loop():
    for step,note in enumerate([69,76,72,76,81,76,72,71,69,72,77,76,72,69,65,67,67,72,76,79,84,79,76,72,71,74,79,74,71,67,68,71]):
        length=round(rate*30*(step+1)/a.bpm)-round(rate*30*step/a.bpm)
        bass=[45,41,48,43][step//8]
        for i in range(length):
            t=i/rate
            def s(n):return m.sin(m.tau*440*2**((n+a.key-69)/12)*t)
            env=min(1,i/240,(length-1-i)/600)
            yield env*((.35*s(note)+.11*s(note+12))*m.exp(-10*t)+.27*s(bass)*m.exp(-5*t)+.13*s(bass+7))
write(a.file,loop())
