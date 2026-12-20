# Voice on top of a licensed track: python3 score.py track start out.wav
import sys,subprocess,numpy as np
from scipy.io import wavfile
SR=44100; f,at,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
v=np.load('v.npy').astype(float); fx=np.load('fx.npy').astype(float); n=len(v)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(at),'-i',f,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float).reshape(-1,2)
nz=np.flatnonzero(np.abs(m[:,0])>.02)[0]; m=m[nz:nz+n]; m=np.pad(m,((0,n-len(m)),(0,0))); m*=.13/np.sqrt(np.mean(m[np.abs(m[:,0])>.002]**2))
env=np.convolve(np.abs(v),np.ones(882)/882,'same'); g=np.ones(n); cur=1.0
for s in range(0,n,441): q=.36 if env[s:s+441].max()>.012 else 1.0; cur+=(q-cur)*(.5 if q<cur else .05); g[s:s+441]=cur
t=np.arange(n)/SR; fade=np.clip((n/SR-.05-t)/1.6,0,1)
o=m*(g*fade)[:,None]+fx*.22*(.5+.5*g[:,None])+v[:,None]*1.1
o=np.tanh(o*1.05); wavfile.write('raw.wav',SR,(o/np.abs(o).max()*.93*32767).astype('i2'))
subprocess.run(['ffmpeg','-y','-v','error','-i','raw.wav','-af','loudnorm=I=-15:TP=-1.2:LRA=9','-ar','48000',out],check=True)
a=np.sqrt(np.mean((v[env>.012]*1.1)**2)); b=np.sqrt(np.mean((m*g[:,None])[env>.012]**2)); print(out,round(n/SR,1),'s, voice over music',round(20*np.log10(a/b),1),'dB')
