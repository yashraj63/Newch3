import subprocess, sys, numpy as np
sys.path.insert(0,'/home/claude/build_c3')
from cfg_c3 import V, TOTAL, OFF
import ov_c3 as O
SR=44100; OUT='/home/claude/work/outc3'; SF='/home/claude/work/ref/sfx/'
def load(p,af=None):
    cmd=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
N=int(TOTAL*SR); mix=np.zeros((N,2),np.float32)
nar=load(OUT+'/nar.wav','loudnorm=I=-16:TP=-1.5:LRA=11'); o=int(OFF*SR); mix[o:o+len(nar)]+=nar[:N-o]
bus=np.zeros_like(mix); g=10**(-14/20)
def put(n,t,gn=1.0):
    s=load(SF+n+'.wav')*g*gn; i=int(t*SR)
    if i<0 or i>=N: return
    e=min(N,i+len(s)); bus[i:e]+=s[:e-i]
def count(c0,land,n=9,gn=0.6):
    out=[('tick',c0+(land-c0)*(k/n)**0.8,gn) for k in range(n)]; out.append(('impact',land,0.55)); return out
st=lambda a,g=0.9:('stamp',V(a),g)
tk=lambda a,g=0.8:('tick',V(a),g)
ev=[('riser_short',0.55,0.8)]
ev+=[st(0.1),st(6.1),st(24.1),st(39.6),st(45.5),st(95.8),st(140.0,0.8),st(142.5,0.7)]
ev+=[tk(x) for x in (9.9,16.7,26.7,32.2,51.9,53.78,56.6,59.8,70.76,74.72,77.3,84.8,85.58,86.18,86.94,92.42,101.2,101.84,104.26,109.34,112.46,118.0,124.0,131.12,132.36,133.62,135.36,142.94,143.6,144.18,145.12,146.52)]
ev+=[('impact',V(15.2),0.5),('impact',V(20.9),0.5),('impact',V(31.0),0.55),('impact',V(38.0),0.55),('impact',V(67.4),0.5),('impact',V(82.0),0.5),('impact',V(120.9),0.55),('impact',V(126.0),0.5)]
ev+=[('whoosh_up',V(x),0.6) for x in (9.65,26.5,45.35,59.55,77.05,95.65,101.0,117.85,123.85,139.85)]
for c0,l in ((13.9,15.2),(19.7,20.9),(29.7,31.0),(36.86,38.0),(65.7,67.4),(80.76,82.0),(119.62,120.9),(125.16,126.0)): ev+=count(V(c0),V(l),n=8,gn=0.5)
for n,t,gn in ev: put(n,t,gn)
mix+=bus
dr=load(SF+'drone_bed_30s.wav')*10**(-34/20)
bed=np.tile(dr,(int(TOTAL*SR/len(dr))+1,1))[:N]
env=np.ones(N,np.float32); fi,fo=int(1.5*SR),int(2.0*SR)
env[:fi]=np.linspace(0,1,fi); env[-fo:]=np.linspace(1,0,fo)
mix+=bed*env[:,None]
t0=int((TOTAL-1.1)*SR); mix[t0:]*=np.linspace(1,0,N-t0)[:,None]
mix=np.clip(mix,-0.98,0.98); mix.tofile(f'{OUT}/mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',f'{OUT}/mix.f32',f'{OUT}/mix.wav'],check=True)
print('audio done',len(ev))
