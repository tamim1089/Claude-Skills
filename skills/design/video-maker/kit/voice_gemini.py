import os,json,base64,urllib.request,time,wave,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from cast import L
K=os.environ['GEMINI_API_KEY']; N=[i for i,l in enumerate(L) if l[2]=='Puck']
def ask(model,voice,text,out):
    for _ in range(9):
        b={'contents':[{'parts':[{'text':text}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':voice}}}}}
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',json.dumps(b).encode(),{'content-type':'application/json','x-goog-api-key':K}),timeout=90))
            pcm=base64.b64decode(next(p['inlineData'] for p in d['candidates'][0]['content']['parts'] if 'inlineData' in p)['data'])
            if pcm[:4]==b'RIFF': open(out,'wb').write(pcm)
            else:
                w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
            return out,model,'ok'
        except urllib.error.HTTPError as e: t=e.read().decode(); err=f'{e.code} {t[:80]}'; time.sleep(float((re.findall(r'"retryDelay": "([\d.]+)',t) or [6])[0])+1)
        except Exception as e: err=str(e)[:100]; time.sleep(2)
    return out,model,err
narr='\n\n'.join('[excited] '+L[i][3] for i in N)
J=[('gemini-3.8-flash-tts','Puck',narr,'vo/N2.wav'),('gemini-3.8-flash-tts','Leda','[worried] '+L[18][3]+'\n\n[cheerful] '+L[21][3],'vo/T.wav'),('gemini-3.8-flash-tts','Orus','[cheerful] '+L[22][3],'vo/22.wav'),
('gemini-3.8-flash-lite-tts','Kore',L[17][3],'vo/17.wav'),('gemini-3.8-flash-lite-tts','Kore','[cheerful] '+L[24][3],'vo/24.wav')]
with ThreadPoolExecutor(5) as ex:
    for r in ex.map(lambda j:ask(*j),J): print(*r,flush=True)
print('VODONE',flush=True)
