from co19 import *
EX2b='static bool gev(u32 a, const u32& b) { return a >= b; }\n  static bool grv(const u32& a, u32 b) { return a >= b; }\n  static bool gvv(u32 a, u32 b) { return a >= b; }\n  static const u32& idr(const u32& a) { return a; }\n  static u32 idv(u32 a) { return a; }\n  '
import co14
CMP={'a':'Bs<E>::ge(s.size(), #)','b':'Bs<E>::gev(s.size(), #)','c':'Bs<E>::grv(s.size(), #)','d':'Bs<E>::gvv(s.size(), #)','e':'({ const u32& z_ = #; s.size() >= z_; })','f':'({ u32 z_ = s.size(); z_ >= #; })','g':'({ const u32& z_ = s.size(); z_ >= #; })','h':'s.size() >= Bs<E>::idr(#)','i':'s.size() >= Bs<E>::idv(#)','j':'Bs<E>::idr(s.size()) >= #','k':'s.fits(#)','l':'s.fitv(#)','m':'!(s.size() < #)','n':'Bs<E>::ges(&s, #)'}
AS={'1':'const u32& k = @; c = k; if (^) break;','2':'u32 k = @; c = k; if (^) break;','3':'c = @; const u32 k = c; if (^) break;','4':'const u32& k = (c = @); if (^) break;','5':'const u32& k = @; if (^) { c = k; break; } c = k;','6':'const u32& k = @; bool z = ^; c = k; if (z) break;','7':'u32 q = @; const u32& k = q; c = q; if (^) break;','8':'u32 q = @; const u32& k = q; c = k; if (^) break;'}
def m20(a,q,i,e,o='t',lo='a',x=0,d=0,ft='0',r='0',ap='0'):
  TT['zz']=0
  t=AS[a].replace('^',CMP[q].replace('#','k')); nm='Z'+a+q; TT[nm]=t
  return m16(nm,r,i,lo,o,ap,x,e,d,ft).replace(EX2,EX2+EX2b)
if __name__=='__main__':
  J=[(m20(a,q,i,e),a+q+i+str(e)) for a in AS for q in CMP for i in 'ra0s' for e in (0,1)]
  print(len(J))
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:fe(j[0]),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r: d[r].append(j[1])
  print(sum(r is None for r in R))
  for k in sorted(d,key=lambda k:(-k[0],k[3]))[:24]: print(k,len(d[k]),d[k][:9])
