import subprocess,numpy as np,glob
for f in sorted(glob.glob('mus/*.mp3')):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','11025','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4')
    if len(x)<11025*20: print(f,'short',len(x)/11025); continue
    h=256; e=np.array([np.sum(np.abs(np.fft.rfft(x[i:i+512]*np.hanning(512)))[1:]) for i in range(0,min(len(x),11025*100)-512,h)]); o=np.maximum(0,np.diff(e)); r=11025/h
    a=np.correlate(o-o.mean(),o-o.mean(),'full')[len(o)-1:]; lo,hi=int(r*60/170),int(r*60/85); k=lo+np.argmax(a[lo:hi])
    w=[round(20*np.log10(1e-6+np.sqrt(np.mean(x[i*110250:(i+1)*110250]**2))),1) for i in range(min(10,len(x)//110250))]
    print(f,round(len(x)/11025),'s tempo',round(60*r/k),'beat strength',round(a[k]/a[0],2),'loudness per 10s',w)
