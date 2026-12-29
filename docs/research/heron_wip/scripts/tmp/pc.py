import sys,re,glob,itertools; sys.path.insert(0,'build/heron')
from nsc import *
mt=set(open('/tmp/claude-0/s/mt').read().split())
L=[]
for l in open('/tmp/claude-0/allns.txt'):
  m=re.findall(r'[0-9a-f]{8}',l)
  if m: L.append(m[0])
import os
fs=sorted(glob.glob('build/heron/uk/*.cpp'),key=os.path.getmtime,reverse=True)
seen=set(open('/tmp/claude-0/pc.seen').read().split())
R=re.compile(r'(?m)^(extern "C" )?((?:static )?)(?:__attribute__\(\((?:__)?noinline(?:__)?\)\) )?((?:struct )?[A-Za-z_][\w]*(?: [\w]+)?[ \*]*?)(?:__attribute__\(\((?:__)?noinline(?:__)?\)\) )?(stub_\w+)\(([^{;]*)\) *\{')
for f in fs:
  ad=os.path.basename(f)[:-4]
  if ad in mt or not re.fullmatch('[0-9a-f]{8}',ad): continue
  s=open(f).read()
  D=[(m.start(),(m.group(2)+m.group(3)).strip(),m.group(4),m.group(5)) for m in R.finditer(s)]
  D=[d for d in D if not d[1].endswith('void') and '__attribute__((const))' not in s[max(0,d[0]-200):d[0]]]
  if not D or len(D)>12 or ad in seen: continue
  b0=ns(s)
  if b0==0 or b0>150000: continue
  open('/tmp/claude-0/pc.seen','a').write(ad+'\n'); best=b0;bs=s;w=''
  def mk(c):
    t=s
    for p,r,n,a in sorted(c,reverse=True): t=t[:p]+'extern "C" %s %s(%s) __attribute__((const));\n'%(r,n,a)+t[p:]
    return t
  C=[(d,) for d in D]+([tuple(D)] if len(D)>1 else [])
  good=[]
  for c in C:
    t=mk(c)
    try: v=ns(t)
    except Exception: continue
    if v<b0 and len(c)==1: good.append(c[0])
    if v<best: best=v;bs=t;w=[d[2] for d in c]
  if len(good)>1:
    t=mk(tuple(good)); v=ns(t)
    if v<best: best=v;bs=t;w=[d[2] for d in good]
  if best<b0:
    print(ad,b0,best,w,flush=True); open(f,'w').write(bs)
