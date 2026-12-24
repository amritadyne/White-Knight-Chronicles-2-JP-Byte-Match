import sys,os
import nb3; from nb3 import *
F.clear()
from mam import main
from hc import hc
P=[]
for q in QQ[:24:2]:
  for mt in ('bool','u8','char','signed char','volatile u8'):
    for ty in ('bool','u8','char','int'):
      for od in ('o->b = b; *out = o; return 0;','*out = o; o->b = b; return 0;','int r9 = 0; o->b = b; *out = o; return r9;'):
        if ' return 0;' not in q: continue
        P.append(q.replace('{ bool b; inline','{ %s b; inline'%mt).replace('const char* s, bool b, int m','const char* s, %s b, int m'%ty).replace('o->b = b; *out = o; return 0;',od).replace('*out = o; o->b = b; return 0;',od))
P=list(dict.fromkeys(P)); print(len(P))
C('00b7e84c','PvPP2ObPKcbi',*P)
if __name__=='__main__':
  if len(sys.argv)<2 or sys.argv[1][0]=='0': main()
  else:
    hc('00affcec','._Z1fP2TzPK2Or',b0.replace(L,'@@'),S_[:9]+S_[9:],14)
    n=34 if sys.argv[1]=='x' else 33
    for n in (34,33,32):
      try: os.remove(os.environ['S']+'/hc_00b60660.json')
      except OSError: pass
      z=[p for p in P0660 if 'if (fn_00b604a0(this, &d)) { a4 = p; ok = true; a8 = x; }' in p and 'a48 = 0; Rd d' in p][-1].replace('Rd d(p);','void* q = p; Rd d(q);').replace('z[35]','z[%d]'%n)
      hc('00b60660','._ZN1TC1EPvj',z.replace('{ a4 = p; ok = true; a8 = x; }','{ @@ }'),['a4 = p;','ok = true;','a8 = x;'],3)
