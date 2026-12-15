import json, numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
aud=np.fromfile('narr.f32',dtype=np.float32)
segs,info=m.transcribe(aud,language='pt',word_timestamps=True,beam_size=1,vad_filter=False)
out=[]
for s in segs:
    out.append({'s':round(s.start,2),'e':round(s.end,2),'t':s.text.strip(),'w':[[round(w.start,2),round(w.end,2),w.word.strip()] for w in s.words]})
    print(f"{s.start:7.2f} {s.text.strip()}",flush=True)
json.dump(out,open('words.json','w'),ensure_ascii=False)
print('DONE')
