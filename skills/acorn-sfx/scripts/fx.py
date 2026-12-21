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
p.add_argument('sound',choices=['swing','hit','coin'])
p.add_argument('--seed',type=int,default=42)
a=p.parse_args()
rng=random.Random(a.seed)
pitch=rng.uniform(.94,1.06)
def fx():
    low=0
    for i in range(rate//2):
        t=i/rate
        low=.78*low+.22*rng.uniform(-1,1)
        def tone(hz):return m.sin(m.tau*hz*t*pitch)
        if a.sound=='swing':
            v=(low+.09*tone(600-720*t))*m.exp(-170*(t-.17)**2)
        elif a.sound=='coin':
            v=.55*tone(1175)*m.exp(-12*t)+.38*tone(1760)*m.exp(-9*abs(t-.08))
        else:
            v=.52*tone(140-126*t)*m.exp(-23*t)+.35*low*m.exp(-35*t)+.23*tone(1821)*m.exp(-14*t)
        yield v*min(1,i/80,(rate//2-1-i)/900)
write(a.file,fx())
