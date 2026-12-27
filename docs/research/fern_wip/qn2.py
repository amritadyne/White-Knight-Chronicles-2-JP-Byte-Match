import qn1
from qn1 import *
X=['(k == 3) ? 8 : 0']
for c,cc in (('k == 3','k != 3'),):
  for e in ('(k == 3)','(k == 3 ? 1 : 0)','(k != 3 ? 0 : 1)','!(k != 3)','(1 - (k != 3))','((k != 3 ? -1 : 0) + 1)','(-(k != 3) + 1)','(1 + -(int)(k != 3))'):
    for m in ('%s * 8','8 * (s64)%s','8 * (u64)%s','(s64)%s << 3','(s64)(8 * %s)','(u32)%s * 8ULL','(int)%s * 8LL'): X.append(m%e)
  X+=['(k != 3 ? -8 : 0) + 8','8 + (s64)(k != 3 ? -8 : 0)','(-(s64)(k != 3) & ~7) + 8','(-(s64)(k != 3) & -8) + 8','(s64)(k != 3 ? -1 : 0) * 8 + 8','8 - 8 * (s64)(k != 3)','k != 3 ? 0LL : 8LL','(k != 3 ? -1LL : 0LL) * 8 + 8','((k != 3 ? -1 : 0) & ~7LL) + 8']
o['X']=X
def neg(e): return ['unlikely(%s)'%e,e]
o['5']=neg('*(const u8*)path == 0')+[x for e in ('*(const u8*)path < 1','*(const u8*)path <= 0','*(const u8*)path - 1 < 0','(int)*(const u8*)path - 1 < 0','!(*(const u8*)path > 0)','!(*(const u8*)path >= 1)','ln(path) == 0','ln(path) < 1','*(const char*)path <= 0','(s8)*path - 1 < 0') for x in neg(e)]
qn1.s=qn1.s.replace('static inline bool badx','static inline int ln(const char* p) { return *(const u8*)p; }\nstatic inline bool badx',1)
B0='o->a144 = d; o->a192 = d; o->a128 = 88; o->a168 = 88;'
o['B']=[]
for p in permutations(['@1->a144 = d;','@1->a192 = d;','@1->a128 = 88;','@1->a168 = 88;']): 
  for q in ('@1->a192 = d; @1->a168 = @X;','@1->a168 = @X; @1->a192 = d;'): o['B'].append('if (k == 1) { '+' '.join(p)+' } else { '+q+' }')
o['K']=[o['K'][2]]+o['K'][:2]+o['K'][3:]
o['X']=['(k == 3) ? 8 : 1','(k != 3) ? 1 : 8','k == 3 ? 8LL : 1LL','k == 3 ? sizeof(u64) : 1']
qn1.s=qn1.s.replace('static inline bool badx','static inline bool em(const char* p) { return *(const u8*)p == 0; }\nstatic inline bool em2(const char* p) { return p == 0 || *(const u8*)p == 0; }\nstatic inline bool em3(const char* p) { bool b = *(const u8*)p == 0; return b; }\nstatic inline int em4(const char* p) { return *(const u8*)p == 0; }\nstatic inline bool ne(const char* p) { return *(const u8*)p != 0; }\nstatic inline bool badx',1)
o['5']+=['em(path)','unlikely(em(path))','em3(path)','unlikely(em3(path))','unlikely(em4(path))','em4(path)','unlikely(!ne(path))','!ne(path)','!likely(ne(path))']
o['K']+=[x.replace('@4 || @5','unlikely(em2(path))') for x in o['K'] if '@4 || @5' in x]+[x.replace('@4 || @5','em2(path)') for x in o['K'] if '@4 || @5' in x]
o['K']+=['bool e = *(const u8*)path == 0; '+o['K'][0].replace('@5',x) for x in ('unlikely(e)','e')]
if __name__=='__main__': desc(a,o,g,85)
