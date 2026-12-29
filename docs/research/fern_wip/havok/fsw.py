import os,re,glob,subprocess
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; done={l.split()[0] for l in open(S+'/m_now.txt')}|{l.split()[0] for l in open(S+'/qsyms.txt')}
done|={l.split()[0] for l in open('/home/user/land/build/check.log') if ' MATCH' in l}
H='static inline float FA_(float x) { float r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }\nstatic inline double FB_(double x) { double r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }\nstatic inline float SQ_(float x) { float r; __asm__("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }\n'
fs={}
for d in ('keep','best','hp'):
  for f in glob.glob(S+'/%s/*.cpp'%d):
    s=open(f,errors='ignore').read(); m=re.findall(r'// as \.\S+ ([0-9a-f]{8})',s)
    if not m or all(a in done for a in m) or not re.search(r'__builtin_(fabs|sqrt)|\b__?fabsf?\(|\bfabsf?\(',s) or len(s)>120000: continue
    fs.setdefault(m[-1],{})[s]=f
def pct(s,g):
  open(g,'w').write(s); lo=int(re.findall(r'// as \.\S+ ([0-9a-f]{8})',s)[-1],16); fl=['-O3','-fno-strict-aliasing','-fno-exceptions'] if lo>=0xc80000 else ['-O2']
  o=subprocess.run(['python3','tools/try.py',g]+fl,capture_output=True,text=True).stdout
  m=re.findall(r' +([\d.]+)%',o); os.remove(g); return float(m[-1]) if m else -1
def go(x):
  a,ss=x; r=[]
  for n,(s,f) in enumerate(ss.items()):
    if 'wkc2.h' not in s: s='#include "wkc2.h"\n#include <altivec.h>\n'+s
    i=[m.end() for m in re.finditer(r'^#include.*\n',s,re.M)][-1]
    b=pct(s,'build/try/fsw_%s_%d.cpp'%(a,n))
    for v,(fa,fb) in enumerate((('FA_','FA_'),('FA_','FB_'))):
      t=re.sub(r'__builtin_fabsf|\b_?_?fabsf(?=\()',fa,s); t=re.sub(r'__builtin_fabs\b|\b_?_?fabs(?=\()',fb,t); t=re.sub(r'__builtin_sqrtf?\b','SQ_',t)
      p=pct(t[:i]+H+t[i:],'build/try/fsw_%s_%d.cpp'%(a,n)); r.append((p,b,v,f,t[:i]+H+t[i:]))
  p=max(r,key=lambda z:z[0]); 
  if p[0]>p[1] and p[0]>=max(z[1] for z in r): open(S+'/fsw/%s.cpp'%a,'w').write(p[4]); return a,p[0],p[1],p[2],p[3]
os.makedirs(S+'/fsw',exist_ok=True); print(len(fs),'functions',flush=True)
with ThreadPoolExecutor(3) as p:
  for r in p.map(go,fs.items()):
    if r: print('%s %.2f (%.2f) v%d %s'%(r[0],r[1],r[2],r[3],os.path.basename(r[4])),flush=True)
print('end')
