from rf1 import *
import re
s=open(S+'/keep/cv_00b58fe0.cpp').read()
o='if (o.p) fn_00b2df78(o.p); p = o.p;'; print(o in s)
V=[s.replace(o,x) for x in ('p = o.p; if (p) fn_00b2df78(p);','Do* q = o.p; p = q; if (q) fn_00b2df78(q);','Do* q = o.p; if (q) { p = q; fn_00b2df78(q); } else p = q;')]; V+=[v.replace('Rp { Do* p;','Rp { Do* volatile p;') for v in V]+[v.replace('const Rp& r)','const volatile Rp& r_) { const Rp& r = (const Rp&)r_;',1).replace('; {',';',1) for v in V]
try2('00b58fe0',V,700)
s=open(S+'/keep/cv_00aaecdc.cpp').read()
o='e->m_0 + e->m_8 * q->m_24'
V=[s.replace(o,x) for x in ('e->m_0 + q->m_24 * e->m_8','q->m_24 * e->m_8 + e->m_0','&e->m_0[q->m_24 * e->m_8]','(char*)((u32)e->m_0 + q->m_24 * e->m_8)','(char*)(q->m_24 * e->m_8 + (u32)e->m_0)')]
V+=[s.replace('return '+o+';',x) for x in ('int k = q->m_24; return e->m_0 + k * e->m_8;','int k = q->m_24; return e->m_0 + e->m_8 * k;','char* b = e->m_0; int k = q->m_24; return b + k * e->m_8;','int m = e->m_8; int k = q->m_24; return e->m_0 + m * k;','int k = q->m_24; int m = e->m_8; return e->m_0 + k * m;','char* b = e->m_0; int m = e->m_8; return b + q->m_24 * m;','int m = e->m_8 * q->m_24; return e->m_0 + m;','int m = q->m_24; m *= e->m_8; return e->m_0 + m;','int m = e->m_8; m *= q->m_24; return e->m_0 + m;')]
V+=[v.replace('int m_8;','volatile int m_8;') for v in V]+[v.replace('char* m_0; int z; int m_8;','char* m_0; int z; u32 m_8;') for v in V]
try2('00aaecdc',V,500)
s=open(S+'/keep/cv_00ad3274.cpp').read()
V=[]
for a in ('*p == 0','*p_c == 0','!*p','*(const u8*)p == 0'):
 for b in ('b.s, p, 256','b.s, (const char*)p_c, 256'):
  for sg in ('volatile char* p_c','const volatile char* p_c','const char* p_c','char* p_c','const u8* p_c','void* p_c','u32 p_c'):
   if '*p_c' in a and ('u32' in sg or 'void' in sg): continue
   V.append(s.replace('*p == 0',a).replace('b.s, p, 256',b).replace('volatile char* p_c',sg))
try2('00ad3274',V,600)
