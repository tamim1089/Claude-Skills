# Music and sound effects, made from scratch. Scene times come from ad/src/tl.json.
import numpy as np,json,sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
S=sys.argv[1]; SR=44100; tl=json.load(open(S+'/ad/src/tl.json')); starts=tl['starts']; nat=tl['natural']; end=tl['end']; fps=30
N=int((end/fps+0.5)*SR); bus=np.zeros((N,2)); rng=np.random.default_rng(7)
def put(x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:N-i]; bus[i:i+len(x),0]+=x*g*(1-max(pan,0)); bus[i:i+len(x),1]+=x*g*(1+min(pan,0))
t=lambda d: np.arange(int(d*SR))/SR
def band(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def pluck(f,d=1.1):
    n=int(SR/f); b=rng.uniform(-1,1,n); b=np.convolve(b,[.5,.5],'same'); o=np.zeros(int(d*SR)); p=0
    for i in range(len(o)):
        o[i]=b[p]; q=(p+1)%n; b[p]=0.4975*(b[p]+b[q]); p=q
    return o*np.minimum(1,(len(o)-np.arange(len(o)))/2000)
def doum(): x=t(.45); return np.sin(2*np.pi*(62*x+26*(1-np.exp(-x*28))/28*4))*np.exp(-x*9)
def tek(): x=t(.09); return band(rng.normal(0,1,len(x)),2200,7000)*np.exp(-x*60)
def clap(): x=t(.16); return band(rng.normal(0,1,len(x)),900,4200)*np.exp(-x*26)
def whoosh(): x=t(.5); n=rng.normal(0,1,len(x)); lo=band(n,300,1200); hi=band(n,1200,5200); k=np.sin(np.pi*x/.5)**2; return (lo*(1-x/.5)+hi*(x/.5))*k
def pop(f=520): x=t(.09); return np.sin(2*np.pi*(f*x+f*2.2*x*x*4))*np.exp(-x*38)
def click(): x=t(.04); return np.sin(2*np.pi*1500*x)*np.exp(-x*130)+.4*band(rng.normal(0,1,len(x)),2500,8000)*np.exp(-x*200)
def ding(): x=t(.9); return sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,a,d in((1318,.6,5),(1975,.4,6),(2637,.2,8)))
def thud(): x=t(.4); return np.sin(2*np.pi*(90*x-60*x*x))*np.exp(-x*11)
def shutter(): x=t(.05); n=band(rng.normal(0,1,len(x)),1500,9000)*np.exp(-x*70); return np.concatenate([n,np.zeros(int(.05*SR)),n*.8])
def coin(): x=t(.6); return (np.sin(2*np.pi*2093*x)+.7*np.sin(2*np.pi*3136*x))*np.exp(-x*9)
fx=dict(whoosh=(whoosh,.55),pop=(pop,.35),click=(click,.5),ding=(ding,.28),thud=(thud,.8),shutter=(shutter,.7),coin=(coin,.22))
D=tl['durations']
for s,f,k in tl['events']:
    put(fx[k][0](),(starts[s]+f*D[s]/nat[s])/fps,fx[k][1],rng.uniform(-.25,.25))
# A 120 bpm groove: frame drum, clap and plucked strings in the Hijaz scale on D.
beat=.5; hz={n:146.83*2**(k/12) for n,k in zip('DefGabcd',(0,1,4,5,7,8,10,12))}; cache={}
riffs=['D.fGf.eD','G.abaGfe','D.fGa.Gf','e.f.eD..']; m=np.zeros_like(bus); keep=bus; bus=m
bars=int(end/fps/2)+1
for b in range(bars):
    T=b*2.0; quiet=(T*fps<starts[1]-40 and T<1.5)
    for k,ch in enumerate(riffs[b%4]):
        if ch!='.':
            if ch not in cache: cache[ch]=(pluck(hz[ch]),pluck(hz[ch]*2,.8))
            put(cache[ch][0],T+k*.25,.5,-.25); 
            if b%8>=4: put(cache[ch][1],T+k*.25,.22,.35)
    if not quiet:
        for k,g in((0,1),(.75,.6),(1,.9),(1.75,.5)): put(doum(),T+k,.62*g)
        for k in(.25,.5,1.25,1.5,1.875): put(tek(),T+k,.3,.2)
        if b>=4:
            for k in(.5,1.5): put(clap(),T+k,.26,-.1)
        for k in range(8): put(tek()[:1500],T+k*.25+.125,.1,.4)
m=bus/np.abs(bus).max(); f=np.minimum(1,(N-np.arange(N))/(SR*1.6))[:,None]; m*=f
np.save(S+'/music.npy',m.astype('f4')); e=keep/np.abs(keep).max(); np.save(S+'/fx.npy',e.astype('f4'))
x=np.tanh(1.15*(m*float(sys.argv[2] if len(sys.argv)>2 else .5)+e*.6)); wavfile.write(S+'/ad/public/mix.wav',SR,(x/np.abs(x).max()*.89*32767).astype('i2')); print('mix',round(N/SR,1),'s')
