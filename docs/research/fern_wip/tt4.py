import subprocess,os,re
S=os.environ['S']; os.makedirs(S+'/tt',exist_ok=True)
G='tools/ppu-gcc/bin/ppu-lv2-g++'
import glob
if not os.path.exists(G): G=[g for g in glob.glob('tools/ppu-gcc/**/*',recursive=True) if g.endswith('g++')][0]
T={'2int':'struct Pp { int a, b; };','c8':'struct Pp { u8 c[8]; };','bf':'struct Pp { u32 a:8, b:24; u32 c; };','un':'struct Pp { union { struct { int a, b; }; u64 v; }; };','s4':'struct Pp { u16 a[4]; };','u64s':'struct Pp { u64 v; };','raw':'typedef u64 Pp;','2u':'struct Pp { u8 a; u8 b; u16 c; u32 d; };','vv':'struct Pp { int a, b; Pp& operator=(const Pp&); };'}
H='''typedef u64 __attribute__((may_alias)) ua;
static inline u64 F1(Pp p) { return *(u64*)&p; }
static inline u64 F2(const Pp& p) { return *(const u64*)&p; }
static inline u64 F3(const Pp& p) { union { Pp q; u64 v; } u; u.q = p; return u.v; }
static inline u64 F4(const Pp& p) { u64 v; __builtin_memcpy(&v, &p, 8); return v; }
static inline u64 F5(const Pp& p) { return *(const ua*)&p; }
static inline u64 F6(const Pp& p) { return *(const volatile u64*)&p; }
static inline u64 F7(const Pp* p) { return *(const u64*)(u32)p; }
extern "C" int e1(u64); extern "C" int e2(int,u64); extern "C" int p1(Pp); extern "C" int p2(int, Pp);
'''
X=['F1(id)','F2(id)','F3(id)','F4(id)','F5(id)','F6(id)','F7(&id)','PV']
seen={}
for k,t in T.items():
  src='#include "wkc2.h"\n'+t+'\n'+H; n=0; names=[]
  for a in X:
    for b in X:
      ea='p1(id)' if a=='PV' else 'e1(%s)'%a; eb='p2(x, id)' if b=='PV' else 'e2(x, %s)'%b
      src+='extern "C" int t%d(Pp id, int x) { if (%s) return 3; return %s; }\n'%(n,ea,eb); names.append((a,b)); n+=1
  f=S+'/tt/b.cpp'; open(f,'w').write(src)
  r=subprocess.run([G,'-O2','-Iinclude','-S','-o','-',f],capture_output=True,text=True)
  if not r.stdout: print(k,r.stderr[:300]); continue
  for i,(a,b) in enumerate(names):
    m=re.search(r'\.t%d:\n(.*?)\.size'%i,r.stdout,re.S) or re.search(r'\.L\.t%d:\n(.*?)\.size'%i,r.stdout,re.S)
    B=[' '.join(l.split()) for l in m[1].split('\n') if l.startswith('\t') and not l.strip().startswith('.')]
    pre=B[:[j for j,l in enumerate(B) if l.startswith('bl ')][0]]; post=B[len(pre):]
    st=[l for l in pre if re.match(r'st\w+ \d+,\d+\(1\)',l) and not re.match(r'std (0|31|30|29|28|27|26),',l)]
    ld=[l for l in post if re.match(r'ld [349],\d+\(1\)',l)]
    if len(st)==1 and ld and not any(re.match(r'(lwz|lhz|lbz|ld) ',l) for l in pre): print(k,a,b,st,ld)
