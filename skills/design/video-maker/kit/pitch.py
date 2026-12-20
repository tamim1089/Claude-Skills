import subprocess,numpy as np,sys
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4'); P=[]
    for i in range(0,len(x)-800,320):
        w=x[i:i+800]
        if np.sqrt(np.mean(w**2))<.03: continue
        a=np.correlate(w-w.mean(),w-w.mean(),'full')[799:]; k=40+np.argmax(a[40:230]); 
        if a[k]>.45*a[0]: P.append(16000/k)
    print(f,round(len(x)/16000,1),'s pitch median',round(np.median(P)),'spread',round(np.percentile(P,90)-np.percentile(P,10)),'Hz')
