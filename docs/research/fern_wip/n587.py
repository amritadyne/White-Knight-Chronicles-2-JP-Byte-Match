import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n586; from n586 import *; from sh import shape
AI='__attribute__((always_inline)) '
h=H
DT='  ~Bs() { tidy(true); }'; assert DT in h
HV={'0':h,'a':h.replace(DT,'  '+AI+'~Bs() { tidy(true); }'),
'b':h.replace(DT,'  void td2() { tidy(true); }\n  ~Bs() { td2(); }'),
'c':h.replace(DT,'  '+AI+'~Bs() { tidy(true, 0); }'),
'd':h.replace(DT,'  '+AI+'void td2() { tidy(true); }\n  ~Bs() { td2(); }')}
def w3(k,K,hh):
  t=w(K); t=t.replace(inc,HV[hh]); 
  if k: t=t.replace('  void tidy(bool built = false, u32 n = 0) {','  void tidy(bool built = false, u32 n = 0) __asm__("fn_010579a4") {') 
  return t
def cls(K,hh):
  try: o=comp(sy,w3(0,K,hh),['-O2'])
  except Exception as e: return 'E'+str(e)[:60]
  t=o[-14:]; eh='C' if any(x.startswith('li r4,1') for x in t) else 'I'
  n=sum(x=='li r4,1' for x in o); return len(o),eh,n
if __name__=='__main__':
  for hh in HV:
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda K:(K,cls(K,hh)),range(500,900,8)))
    g=[]
    for K,c in R:
      if not g or g[-1][1]!=c: g.append((K,c))
    print(hh,g[:14])
