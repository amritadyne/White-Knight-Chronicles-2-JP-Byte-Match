import z3; from z3 import *
o4=dict(F['00b5f340']); F.clear()
U='Su s; s.b = rf; s.a = mp(fc); t->put<Su>(12, s);'
for i in range(6):
  t=o4['u8%d'%i].replace('if (v & 4) m |= 1; if (v & 8) m |= 8;','if (v & 4) m |= 8; if (v & 8) m |= 1;'); assert U in t
  W3={'0':U,'1':'fin(t, fc, rf);','2':'t->put<Su>(12, mk(fc, rf));','3':'Su s; s.b = rf; s.a = mp(fc); t->putr<Su>(12, s);','4':'Su s; s.b = rf; s.a = mp(fc); Su z = s; t->putr<Su>(12, z);'}
  t=t.replace('void f(','static inline void fin(Tt* t, u32 fc, u32 rf) { %s }\nstatic inline Su mk(u32 fc, u32 rf) { Su s; s.b = rf; s.a = mp(fc); return s; }\nvoid f('%U)
  import re
  m=re.search(r'template <class T> void put\(u16 ty, T v\) \{[^}]*\}',t); assert m
  t=t.replace(m.group(0),m.group(0)+' '+m.group(0).replace('put(','putr(').replace('T v)','const T& v)'))
  for k,w in W3.items():
    A_('00b5f340',k+str(i),t.replace(U+' } }',w+' } }'))
    A_('00b5f340',k+str(i)+'r',t.replace('if (hs) { '+U+' } }','if (!hs) return; '+w+' }'))
if __name__=='__main__': main()
