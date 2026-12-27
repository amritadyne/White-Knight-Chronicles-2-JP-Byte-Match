import subprocess,os,sys
S=os.environ['S']
T={'2int':'struct Pp { int a, b; };','un':'struct Pp { union { struct { int a, b; }; u64 v; }; };','u64':'struct Pp { u64 v; };','c8':'struct Pp { u8 c[8]; };','c8al4':'struct Pp { u8 c[8]; } __attribute__((aligned(4)));','c8al8':'struct Pp { u8 c[8]; } __attribute__((aligned(8)));','v2':'struct Pp { int v[2]; };','v2al8':'struct Pp { int v[2]; } __attribute__((aligned(8)));','nest':'struct Q { u32 s; }; struct Pp { Q a; Q b; };','bf':'struct Pp { u32 a:8, b:24; u32 c; };','s4':'struct Pp { u16 a[4]; };','s4al8':'struct Pp { u16 a[4]; } __attribute__((aligned(8)));','c4i':'struct Pp { u8 a[4]; int b; };','ctor':'struct Pp { int a, b; Pp(); Pp(int); };','cc':'struct Pp { int a, b; Pp(const Pp& o) : a(o.a), b(o.b) {} };','int_u64':'union Pp { u64 v; int a[2]; };','st':'struct Pp { short f; short p; u32 a; };'}
os.makedirs(S+'/tt',exist_ok=True)
import glob
G=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('g++')]
OD=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('objdump')]
for k,t in T.items():
    f=S+'/tt/a.cpp'; open(f,'w').write('#include "wkc2.h"\n'+t+'\nextern "C" int e1(Pp); extern "C" int e2(int,Pp);\nint f(Pp id, int x) { if (e1(id)) return 3; return e2(x, id); }\n')
    r=subprocess.run([G[0],'-O2','-Iinclude','-S','-o','-',f],capture_output=True,text=True)
    body=[l.strip() for l in r.stdout.split('\n') if l.startswith('\t') and not l.strip().startswith('.')]
    print(k,'|',' ; '.join(' '.join(x.split()) for x in body)[:420] or r.stderr[:200])
