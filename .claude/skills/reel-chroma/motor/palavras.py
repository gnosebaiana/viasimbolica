# Tempo de cada palavra e trechos de fala do bruto: v/bin/python palavras.py src.mp4  ->  words.json
# Modelo (uma vez): curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8.tar.bz2 | tar xj
import sys,json,subprocess,numpy as np,sherpa_onnx
sr=16000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vn','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4')
d='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',model_type='nemo_transducer',num_threads=4)
h=160;e=20*np.log10(np.sqrt(np.convolve(x**2,np.ones(320)/320,'same')[::h])+1e-7)
# corta em blocos de até ~13 s, sempre no ponto mais quieto
cortes=[0];n=len(e)
while n-cortes[-1]>1300:
    a=cortes[-1]+600;q=np.convolve(e[a:a+700],np.ones(25)/25,'same');cortes.append(a+int(q[12:-12].argmin())+12)
cortes.append(n);W=[]
for a,b in zip(cortes,cortes[1:]):
    s=r.create_stream();s.accept_waveform(sr,np.concatenate([x[a*h:b*h],np.zeros(8000,'f')]));r.decode_stream(s);ws=[]
    for t,tm in zip(s.result.tokens,s.result.timestamps):
        if t.startswith((' ','▁')) or not ws:ws.append([t.strip(' ▁'),a*.01+tm])
        else:ws[-1][0]+=t
    W+=ws;print(f'[{a*.01:.1f}-{b*.01:.1f}]',' '.join(f'{w}@{t:.2f}' for w,t in ws),flush=True)
json.dump(W,open('words.json','w'),ensure_ascii=False)
on=e>-42;out=[];s=None
for i,v in enumerate(on):
    if v:
        if s is None:s=i
        last=i
    elif s is not None and i-last>14:
        if last-s>6:out.append(f'{s*.01:.2f}-{last*.01:.2f}')
        s=None
print('FALA',out)
