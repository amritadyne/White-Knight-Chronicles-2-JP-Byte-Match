"""dnb.py SECS K/N LO HI MAX: dead statements (dn2) over every near miss of best.txt in [LO,HI) up to MAX; hits to $S/dnb_ADDR.cpp"""
import os,sys,re,difflib,time; S=os.environ['S']; sys.path.insert(0,S); import bat; from dual_c import comp
E=time.time()+int(sys.argv[1]); K,N=map(int,sys.argv[2].split('/')); LO,HI=int(sys.argv[3],16),int(sys.argv[4],16); MX=int(sys.argv[5])
done=set(open(S+'/m_new.txt').read().split()); W=[]
for l in open(S+'/best.txt'):
  p=l.split(None,3)
  if len(p)<4 or p[0] in done or int(p[1])>MX or int(p[1])==0 or not LO<=int(p[0],16)<HI: continue
  f=[q for q in (S+'/best/%s.cpp'%p[0],S+'/'+p[2]) if os.path.exists(q)]
  if f: W.append((int(p[1]),p[0],f[0],p[3].split()))
W.sort(); W=W[K::N]; print(len(W),flush=True)
def dl(TG,O): return sum(1 for l in difflib.unified_diff(TG,O,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---'))
D='static inline __attribute__((always_inline)) void dn_(u32 x) { %s}\n'
for sc,a,f,fl in W:
  if time.time()>E: print('stopped before',a); break
  t=open(f).read(); y=re.findall(r'// as \.(\S+)',t)
  if not y: continue
  y=y[-1]; TG=bat.target(a)
  if 'include "wkc2.h"' not in t: t='#include "wkc2.h"\n'+t
  try: base=dl(TG,comp(y,t,fl))
  except Exception: print(a,'base fails'); continue
  i=t.find('#include "wkc2.h"')
  if i<0: print(a,'no include'); continue
  h=max([m.end() for m in re.finditer(r'(?m)^#include.*\n',t)]+[t.index('\n',i)+1]); body=t[h:]
  # every statement start: after ; { or } followed by a statement
  P=[]
  for m in re.finditer(r'[;{}](\s*)(?=(?:[a-zA-Z_*(+-]))',body):
    q=m.end(); pre=body[:q]; 
    dp=pre.count('(')-pre.count(')')
    if dp: continue
    if body[q:].startswith(('else','case','default','struct','union','typedef','extern','static','template','inline','virtual','operator','while (0)','public','private','enum','__')): continue
    # innermost open brace must belong to a function or block
    d=0; k=q-1
    while k>=0:
      if body[k]=='}': d+=1
      elif body[k]=='{':
        if d==0: break
        d-=1
      k-=1
    if k<0: continue
    ln=body[max(0,k-160):k].rstrip()
    if not (ln.endswith((')','else','do','const','{',';','}',':'))or re.search(r'\)\s*(const|:[^;{}]*)$',ln)) or re.search(r'(struct|union|enum|class)\s+[\w<> ,:]*$',ln): continue
    P.append(q)
  if len(P)>140: P=P[-140:]
  best=(base,None)
  MODE=os.environ.get('DV','1')
  def vars_(q):
    if MODE=='1': return ['1']
    # parameters and locals of the function around q
    k=q; d=0; st=None
    while k>0:
      k-=1
      if body[k]=='}': d+=1
      elif body[k]=='{':
        if d: d-=1
        else: st=k; 
        if st==k and re.search(r'\)\s*(const)?\s*(:[^;{}]*)?$',body[max(0,k-300):k]) and not re.search(r'\b(for|if|while|switch)\s*\([^{};]*\)\s*$',body[max(0,k-300):k]): break
    hd=body[max(0,k-300):k]; pr=re.findall(r'[\w>*&]\s+?[*&]?\s*(\w+)\s*(?=[,)])',hd[hd.rfind('\n')+1:])[-3:]
    lo=re.findall(r'(?:int|u32|\*|&|float|hkBool|s16|u16)\s*(\w+)\s*=[^=]',body[k:q])[-3:]
    r=[v for v in dict.fromkeys(lo+pr) if not v.isdigit()]
    return ['*(u32*)&'+v if 0 else '(u32)(%s)'%v for v in r]
  for z in ((1,4) if MODE=='1' else (1,)):
    d=D%('x = x * 3 + (x >> 1); '*z)
    for q,vv in [(q,v) for q in P for v in vars_(q)]:
      s=t[:h]+d+body[:q]+'dn_('+vv+'); '+body[q:]
      try: r=dl(TG,comp(y,s,fl))
      except Exception: continue
      if r<best[0]: best=(r,s)
      if r==0: break
    if best[0]==0: break
  print(a,base,'->',best[0],len(P),flush=True)
  if best[1]: open(S+'/dnb_%s.cpp'%a,'w').write(best[1])
