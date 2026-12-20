import os, json, base64, urllib.request, wave, re, difflib, time
LINES = ["These five lines of Python make this dragon move. Let's write them from nothing.",
 "This line of Python draws one circle.",
 "Now ask for forty.",
 "It did draw forty. So why do you still see one?",
 "Because they are all in the same place.",
 "The loop counts as it goes: zero, one, two, three. Use that count to move each circle over.",
 "Now let the height follow a wave, and let a clock push the wave along.",
 "Make each circle a little bigger than the one before it.",
 "Everything stays the same except the last line. It used to draw a circle. Now, it draws a dragon."]
def ask(model, voice, text, out):
    b = {'contents': [{'parts': [{'text': text}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}}
    r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent', json.dumps(b).encode(), {'content-type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']})
    d = json.load(urllib.request.urlopen(r, timeout=90))
    pcm = base64.b64decode(next(p['inlineData'] for p in d['candidates'][0]['content']['parts'] if 'inlineData' in p)['data'])
    if pcm[:4] == b'RIFF': open(out, 'wb').write(pcm)
    else:
        w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
for m in ('gemini-3.8-flash-tts', 'gemini-3.8-flash-lite-tts'):
    try: ask(m, 'Charon', '[warm, curious] ' + '\n\n'.join(LINES), 'take2.wav'); print(m); break
    except Exception as e: print(m, str(e)[:100])
from faster_whisper import WhisperModel
n = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
seg, _ = WhisperModel('base.en', device='cpu', compute_type='int8').transcribe('take2.wav', word_timestamps=True)
heard = [(n(w.word), w.start, w.end) for s in seg for w in s.words]
print(' '.join(h[0] for h in heard))
words = [(i, n(w)) for i, l in enumerate(LINES) for w in l.split()]
span = {}
for a, b, size in difflib.SequenceMatcher(None, [w[1] for w in words], [h[0] for h in heard], autojunk=False).get_matching_blocks():
    for k in range(size):
        i = words[a + k][0]; s, e = heard[b + k][1:]
        span[i] = (float(min(span.get(i, (s, e))[0], s)), float(max(span.get(i, (s, e))[1], e)))
json.dump(span, open('span.json', 'w')); print(span)
json.dump([(a, float(b), float(c)) for a, b, c in heard], open('heard.json', 'w'))
