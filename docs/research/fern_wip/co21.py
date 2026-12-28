from co20 import *
EX2b=EX2b+'static bool lee(const u32& b, const u32& a) { return b <= a; }\n  static bool lev(const u32& b, u32 a) { return b <= a; }\n  static bool lvv(u32 b, u32 a) { return b <= a; }\n  static bool lvr(u32 b, const u32& a) { return b <= a; }\n  bool lefi(const u32& b) const { return b <= m_n; }\n  '
import co20; co20.EX2b=EX2b
CMP.update({'A':'Bs<E>::lee(#, s.size())','B':'Bs<E>::lev(#, s.size())','C':'Bs<E>::lvv(#, s.size())','D':'Bs<E>::lvr(#, s.size())','E':'# <= s.size()','F':'s.lefi(#)','G':'# <= Bs<E>::idr(s.size())','H':'!Bs<E>::lee(s.size(), #) || # == s.size()'})
AS.update({'9':'u32 k = @; if (^) { c = k; break; } c = k;','x':'const u32& k = @; if (!(^)) { c = k; continue; } c = k; break;','y':'const u32& k = @; if (^) { c = k; break; } else c = k;'})
if __name__=='__main__':
  J=[(m20(a,q,i,e,r=r,o=o),a+q+i+str(e)+r+o) for a in '59xy' for q in 'aceg'+'ABCDEFG' for i in 'r0' for e in (0,1) for r in '0bfnpq' for o in ('t',)]
  print(len(J))
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:fe(j[0]),J))
  d=defaultdict(list)
  for r,j in zip(R,J):
    if r: d[r].append(j[1])
  print(sum(r is None for r in R))
  for k in sorted(d,key=lambda k:(-k[0],k[3]))[:24]: print(k,len(d[k]),d[k][:9])
