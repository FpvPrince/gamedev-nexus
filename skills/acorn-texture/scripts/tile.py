"""Periodic stylized timber. RGB PNG, OpenGL tangent normals, no external libraries."""
import math as m,struct,zlib,argparse,random
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('folder',type=Path)
p.add_argument('--size',type=int,choices=[64,128,256,512,1024],default=256)
p.add_argument('--seed',type=int,default=1729)
a=p.parse_args()
n=a.size
phase=random.Random(a.seed).random()*m.tau
def field(x,y):
    u,v=m.tau*x/n,m.tau*y/n
    w=v+.036*m.sin(2*u+phase)+.013*m.sin(5*u+v)
    grain=m.sin(19*w+1.6*m.sin(u+v))+.36*m.sin(47*w+2*m.sin(3*u))
    return 0.7-.5*m.cos(2*v)**160+.036*grain
h=[[field(x,y) for x in range(n)] for y in range(n)]
def maps(x,y):
    t=h[y][x]
    dx=(h[y][x-1]-h[y][(x+1)%n])*n/140
    dy=(h[(y+1)%n][x]-h[y-1][x])*n/140
    k=127/m.sqrt(1+dx*dx+dy*dy)
    return (52+145*t,21+99*t,12+56*t),(128+k*dx,128+k*dy,128+k),(235-70*t,)*3,(255*t,)*3
def chunk(kind,data):
    return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data))
a.folder.mkdir()
buffers=[bytearray() for i in range(4)]
for y in range(n):
    for b in buffers:b.append(0)
    for x in range(n):
        for b,rgb in zip(buffers,maps(x,y)):b.extend(round(c) for c in rgb)
for name,b in zip(['albedo','normal_gl','roughness','height'],buffers):
    (a.folder/(name+'.png')).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b))+chunk(b'IEND',b''))
