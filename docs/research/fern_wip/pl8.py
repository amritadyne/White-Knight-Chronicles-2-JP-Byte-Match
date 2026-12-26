import pl7,pl6
from pl7 import *
o3['L']=[o3['L'][12]]; o3['I']=o3['I'][:1]
Ks=['(m & 2ULL) == 0','((u64)m & 2) == 0','!((u64)m & 2)','!(((u64)m & 2) >> 1)','!((s64)(m & 2) != 0)','((m & 2ULL) >> 1) != 1','!b64(m)','!b642(m)','!bs(m)','!bt(m, 1)','!bt2(m, 1)','!bu.b1']
o3['K']=[('if ((m & 0x1c) && unlikely(%s)) return %s;'%(k,f_)) for k in Ks[:11]]+[('if ((m & 0x1c) && !likely(%s)) return %s;'%(k[1:],f_)) for k in Ks[:11] if k[0]=='!']+[('if ((m & 0x1c) && __builtin_expect(%s, 1) == 0) return %s;'%(k,f_)) for k in ('(m >> 1) & 1','m >> 1 & 1UL','(u64)(m >> 1) & 1','(long)(m & 2)','(m & 2) >> 1','bt(m, 1)')]
o3['K']=['bool ro = (m & 0x1c) != 0; '+k.replace('(m & 0x1c)','ro') for k in o3['K']]+o3['K']
pl6.B3=pl6.B3.replace('Op* f(T* t','static inline u64 b64(u64 m) { return m & 2; }\nstatic inline bool b642(u64 m) { return (m & 2) != 0; }\nstatic inline s64 bs(s64 m) { return m & 2; }\nstatic inline long bt(unsigned long m, int i) { return (m >> i) & 1; }\nstatic inline long bt2(unsigned long m, int i) { return m & (1UL << i); }\nOp* f(T* t')
if __name__=='__main__':
    desc(a3,o3,pl6.gen3,60)
