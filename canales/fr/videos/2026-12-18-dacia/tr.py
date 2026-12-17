import json, sys, numpy as np, subprocess
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', '16000', '-f', 'f32le', '/tmp/narr16.f32'], check=True)
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
segs, info = m.transcribe(np.fromfile('/tmp/narr16.f32', dtype=np.float32), language='fr', word_timestamps=True, beam_size=1, vad_filter=False)
res = [{'s': round(s.start, 2), 'e': round(s.end, 2), 't': s.text.strip(), 'w': [[round(w.start, 2), round(w.end, 2), w.word.strip()] for w in s.words]} for s in segs]
json.dump(res, open(out, 'w'), ensure_ascii=False); print('DONE', info.language, res[-1]['e'])
