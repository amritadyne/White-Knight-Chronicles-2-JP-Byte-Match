import subprocess,os,sys
S=os.environ['S']
T={'2int':'struct Pp { int a, b; };','c8':'struct Pp { u8 c[8]; };','bf':'struct Pp { u32 a:8, b:24; u32 c; };','cp':'struct Pp { int a, b; } __attribute__((packed));'}
os.makedirs(S+'/tt',exist_ok=True)
import glob
G=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('g++')]
OD=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('objdump')]
for k,t,A,X in [(k,t,A,X) for k,t in T.items() for A,X in (('u64','*(u64*)&id'),('u64','*(u64*)(u32)&id'),('u64','cv(id)'),('u64','cr(id)'),('u64','cu(id)'))]:
    f=S+'/tt/a.cpp'; open(f,'w').write('#include "wkc2.h"\n'+t+'\nstatic inline u64 cv(Pp p) { return *(u64*)&p; } static inline u64 cr(const Pp& p) { return *(const u64*)&p; } static inline u64 cu(const Pp& p) { union { Pp q; u64 v; } u; u.q = p; return u.v; }\nextern "C" int e1(AA); extern "C" int e2(int,AA);\nint f(Pp id, int x) { if (e1(id)) return 3; return e2(x, id); }\n')
    t0=open(f).read().replace('AA',A).replace('(id)','(%s)'%X).replace('x, id)','x, %s)'%X); open(f,'w').write(t0)
    r=subprocess.run([G[0],'-O2','-Iinclude','-S','-o','-',f],capture_output=True,text=True)
    body=[l.strip() for l in r.stdout.split('\n') if l.startswith('\t') and not l.strip().startswith('.')]
    print(k,X,'|',' ; '.join(' '.join(x.split()) for x in body)[:420] or r.stderr[:200])
