import subprocess,os,sys
S=os.environ['S']
T={'pk':'struct Pp { u64 v; } __attribute__((packed));','pk4':'struct Pp { u64 v; } __attribute__((packed, aligned(4)));','unpk':'struct Pp { union { u64 v; struct { int a, b; }; } __attribute__((packed)); } __attribute__((packed));','unpk4':'union Pp { u64 v; struct { int a, b; } s; } __attribute__((packed, aligned(4)));','vol':'struct Pp { volatile u64 v; };','volun':'union Pp { volatile u64 v; int a[2]; };','bf64':'struct Pp { u64 v:64; };','bfa':'struct Pp { u64 a:32; u64 b:32; };'}
os.makedirs(S+'/tt',exist_ok=True)
import glob
G=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('g++')]
OD=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('objdump')]
for k,t,A,X in [(k,t,A,X) for k,t in T.items() for A,X in (('Pp','id'),('u64','id.v'),('u64','*(u64*)&id'))]:
    f=S+'/tt/a.cpp'; open(f,'w').write('#include "wkc2.h"\n'+t+'\nextern "C" int e1(AA); extern "C" int e2(int,AA);\nint f(Pp id, int x) { if (e1(id)) return 3; return e2(x, id); }\n')
    t0=open(f).read().replace('AA',A).replace('(id)','(%s)'%X).replace('x, id)','x, %s)'%X); open(f,'w').write(t0)
    r=subprocess.run([G[0],'-O2','-Iinclude','-S','-o','-',f],capture_output=True,text=True)
    body=[l.strip() for l in r.stdout.split('\n') if l.startswith('\t') and not l.strip().startswith('.')]
    print(k,X,'|',' ; '.join(' '.join(x.split()) for x in body)[:420] or r.stderr[:200])
