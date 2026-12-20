from PIL import Image,ImageDraw
import glob,sys
fs=sorted(glob.glob(sys.argv[1]+'/*.jpeg')); per=int(sys.argv[3]); ims=[Image.open(f) for f in fs]; w,h=ims[0].size
s=Image.new('RGB',((w+6)*per,(h+6)*((len(ims)+per-1)//per)),'#f0f'); d=ImageDraw.Draw(s)
for i,m in enumerate(ims): p=((w+6)*(i%per),(h+6)*(i//per)); s.paste(m,p); d.text((p[0]+4,p[1]+4),fs[i][-9:-5],fill='red')
s.save(sys.argv[2]); print(s.size)
