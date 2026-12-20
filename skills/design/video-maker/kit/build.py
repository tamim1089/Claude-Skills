# Cuts the voice into lines, times the film to them, and mixes voice, music and effects.
import json,subprocess,re,base64,urllib.request,os,sys
import numpy as np
from scipy.io import wavfile
from cast import L
S=sys.argv[1]; SR=44100; nat=[210,90,180,330,210,300,180,150,210]
def load(f):
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le',S+'/t.raw'],check=True); return np.fromfile(S+'/t.raw','f4').astype(float)
def chunks(x,gap=.2,th=.018):
    h=441; e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]); on=e>th*max(1e-9,np.percentile(e,97)/.12); r=[]; 
    for i in np.flatnonzero(on):
        if r and i-r[-1][1]<=gap*100: r[-1][1]=i+1
        else: r.append([i,i+1])
    return [(max(0,a*h-1300),min(len(x),b*h+2600)) for a,b in r if b-a>6]
def hear(x):
    wavfile.write(S+'/c.wav',SR,(x/max(1e-9,np.abs(x).max())*.8*32767).astype('i2')); subprocess.run(['ffmpeg','-y','-v','error','-i',S+'/c.wav','-c:a','libopus','-b:a','32k',S+'/c.webm'],check=True)
    q=urllib.request.Request('https://lux-liwa.pages.dev/api/hear',json.dumps({'audio':base64.b64encode(open(S+'/c.webm','rb').read()).decode(),'name':'pineapple'}).encode(),{'content-type':'application/json','user-agent':'Mozilla/5.0'})
    try: return json.load(urllib.request.urlopen(q,timeout=25))['text']
    except Exception: return ''
def split(f,idx):
    # Group pieces of speech so each group best matches one line of the script.
    import difflib
    x=load(f); c=chunks(x); t=[hear(x[a:b]) for a,b in c]; keep=[k for k in range(len(c)) if not t[k].lower().startswith(('ananas','thank you'))]; c=[c[k] for k in keep]; t=[t[k] for k in keep]; print([(round((b-a)/SR,1),s) for (a,b),s in zip(c,t)])
    norm=lambda s:' '.join(re.findall(r'[a-z0-9]+',s.lower())); n=len(c); m=len(idx); best={(0,s):(0,None) for s in range(n)}
    for j in range(1,m+1):
        want=norm(L[idx[j-1]][3].replace('أناناس','ananas').replace('Combien ça coûte','combien ca coute'))
        for e in range(j,n+1):
            for s in range(j-1,e):
                if (j-1,s) in best:
                    v=best[(j-1,s)][0]+difflib.SequenceMatcher(None,want,norm(' '.join(t[s:e])),autojunk=False).ratio()*len(want)**.5
                    if (j,e) not in best or v>best[(j,e)][0]: best[(j,e)]=(v,s)
    e=n; out={}
    for j in range(m,0,-1): s=best[(j,e)][1]; out[idx[j-1]]=x[c[s][0]:c[e-1][1]]; print(idx[j-1],'|',' '.join(t[s:e])); e=s
    return out
clip=split(S+'/vo/'+sys.argv[2],[i for i,l in enumerate(L) if l[2]=='Puck']); clip.update(split(S+'/vo/T.wav',[18,21]))
V=sys.argv[3]; AR={22:V+'q.mp3',29:V+'a.mp3',30:'fw.mp3'}
for i,l in enumerate(L):
    if i in AR: x=load(S+'/ar/'+AR[i]); c=chunks(x); clip[i]=x[c[0][0]:c[-1][1]]
    elif i==17: x=load(S+'/vo/17.wav'); c=chunks(x,.12); clip[i]=x[c[0][0]:c[0][1]]; print('17',hear(clip[i]),len(clip[i])/SR)
    elif i not in clip: clip.update(split(f'{S}/vo/{i:02d}.wav',[i]))
def level(x): r=np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2)); return np.tanh(x/r*.16*1.15)/1.05
tempo=1.07
for i in clip:
    x=level(clip[i]); wavfile.write(S+'/a.wav',SR,(x*32767).astype('i2')); t=tempo if L[i][2]=='Puck' else 1.1; subprocess.run(['ffmpeg','-y','-v','error','-i',S+'/a.wav','-af',f'atempo={t},highpass=f=75',S+'/b.wav'],check=True); clip[i]=wavfile.read(S+'/b.wav')[1]/32767
GAP=.12; starts=[]; durs=[]; maps=[]; place=[]; T=0.0
for sc in range(9):
    main=[(l[1],i) for i,l in enumerate(L) if l[0]==sc and len(l)==5]; cr=[(l[1],i) for i,l in enumerate(L) if l[0]==sc and len(l)==6]
    pts=sorted({0,nat[sc]}|{f for f,_ in main}|({92} if sc==0 else set())); ln={f:len(clip[i])/SR for f,i in main}; o=[0.0]
    for a,b in zip(pts,pts[1:]):
        base=(b-a)/30; need=ln.get(a,0)+(GAP if a in ln else 0)
        if b==nat[sc]: need+= {3:1.6,8:1.6,4:.25,5:.3}.get(sc,.1)
        fast=base/(1.0 if a not in ln and not(sc==0 and a==92) else 1.45); o.append(o[-1]+max(need,fast))
    off=lambda f:float(np.interp(f,pts,o)); d=round(o[-1]*30); starts.append(round(T*30)); durs.append(d); maps.append([[round(v*30,2) for v in o[:-1]]+[d],pts])
    for f,i in main+cr: place.append((starts[-1]/30+off(f),i,len(cr)>0 and (f,i) in cr))
    print('scene',sc+1,'%.1fs'%(d/30),[round((b-a)/30/(y-x),2) for a,b,x,y in zip(pts,pts[1:],o,o[1:])]); T+=d/30; T=(starts[-1]+d)/30
end=starts[-1]+durs[-1]; old=json.load(open(S+'/ad/src/tl.json'))
ev=[[s,float(np.interp(f,maps[s][1],maps[s][0])),k] for s,f,k in old.get('raw',old['events'])]
json.dump(dict(starts=starts,natural=nat,durations=durs,end=end,maps=maps,raw=old.get('raw',old['events']),events=ev),open(S+'/ad/src/tl.json','w')); print('total',round(end/30,1))
m=open(S+'/mix.py').read().replace('(starts[s]+f*D[s]/nat[s])/fps','(starts[s]+f)/fps'); open(S+'/mix2.py','w').write(m); subprocess.run(['python3',S+'/mix2.py',S,'.5'],check=True)
mus=np.load(S+'/music.npy').astype(float); fx=np.load(S+'/fx.npy').astype(float); n=len(mus); v=np.zeros(n)
for t,i,c in place: a=int(t*SR); y=clip[i]*(.62 if c else 1); y=y[:max(0,n-a)]; v[a:a+len(y)]+=y
np.save(S+'/v.npy',v.astype('f4')); env=np.abs(v); k=int(SR*.02); env=np.convolve(env,np.ones(k)/k,'same'); g=np.ones(n); cur=1
tg=np.where(env>.012,.3,1.0); step=441
for s in range(0,n,step):
    q=tg[s:s+step].min(); cur+= (q-cur)*(.55 if q<cur else .07); g[s:s+step]=cur
ir=np.exp(-np.arange(int(.12*SR))/(.03*SR))*np.random.default_rng(1).normal(0,1,int(.12*SR)); wet=np.convolve(v,ir/np.abs(ir).sum()*1.4,'full')[:n]
out=(mus*.42*g[:,None]+fx*.5*(.55+.45*g[:,None]))+(v+wet*.35)[:,None]*1.05; out=np.tanh(out*1.1); wavfile.write(S+'/ad/public/mix.wav',SR,(out/np.abs(out).max()*.93*32767).astype('i2')); print('BUILT')
