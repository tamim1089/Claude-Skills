import os, sys, json, base64, urllib.request, urllib.error, wave, time, re
from script import SECTIONS
STYLE = "Read this slowly and warmly, like a kind teacher sitting beside one student, with a gentle pause after every sentence:\n\n"
def ask(voice, text, out, models=(os.environ.get('TTS', 'gemini-3.1-flash-tts-preview'),)):
    for go in range(3):
        for m in models:
            b = {'contents': [{'parts': [{'text': STYLE + text}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}}
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', json.dumps(b).encode(), {'content-type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']}), timeout=120))
                pcm = base64.b64decode(next(p['inlineData'] for p in d['candidates'][0]['content']['parts'] if 'inlineData' in p)['data'])
                if pcm[:4] == b'RIFF': open(out, 'wb').write(pcm)
                else:
                    w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
                print(out, m, flush=True); return
            except urllib.error.HTTPError as e: print(out, m, e.code, flush=True)
            except Exception as e: print(out, m, str(e)[:80], flush=True)
        time.sleep(15)
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'try':
        for v in sys.argv[2:]: ask(v, '\n\n'.join(t for _, t in SECTIONS[0]), f'try_{v}.wav')
    else:
        for k, s in enumerate(SECTIONS): ask(mode, '\n\n'.join(t for _, t in s), f's{k}.wav')
    print('END', flush=True)
