from alt2 import R
import itertools
L=[]
for a,b,c,d in itertools.product(('m_8','m','p->m_8'),repeat=4):
  if (a,b,c,d)!=('m_8',)*4:
    L.append('{ const Mp& m = m_8; const Vr* p = this; for (It i = %s.gi(); %s.ok(i); i = %s.gn(i)) pb(a, %s.gv(i)); }'%(a,b,c,d))
L+=['{ hkArray<const void*>& b = a; const Mp& m = m_8; for (It i = m.gi(); m.ok(i); i = m.gn(i)) pb(b, m.gv(i)); }','{ It i = m_8.gi(); while (m_8.ok(i)) { pb(a, m_8.gv(i)); i = m_8.gn(i); } }','{ It i; i = m_8.gi(); for (; m_8.ok(i); ) { pb(a, m_8.gv(i)); i = m_8.gn(i); } }','{ int i = (int)m_8.gi(); while (m_8.ok((It)i)) { pb(a, m_8.gv((It)i)); i = (int)m_8.gn((It)i); } }']
R('00fd3cf0',[('for (It i = m_8.gi(); m_8.ok(i); i = m_8.gn(i)) pb(a, m_8.gv(i));',L),('struct Mp { struct E',['struct Mq { int z; }; struct Mp { struct E'])],show=900)
CP='V4* a = (V4*)d; const V4* b = (const V4*)s; for (int i = 0; i < 8; i++) { *a = *b; a++; b++; }'
for a in ('00fdef38','00fe166c'):
  s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'%a).read(); i=s.index('static inline void cp('); j=s.index('} }',i)+3 if '} }' in s[i:i+300] else s.index(' }',i)+2
  old=s[i:s.index('template',i)] if a=='00fdef38' else s[i:s.index('template',i)]
  hd='static inline void cp(T* d, const T* s) { '
  N=[]
  for t in ('void* d, const void* s','T* d, const T* s','T& d, const T& s'):
    am='&' if '&' in t else ''
    for b in ('V4* a = (V4*)%sd; const V4* b = (const V4*)%ss; for (int i = 0; i < 8; i++) { *a++ = *b++; }'%(am,am),'V4* a = (V4*)%sd; const V4* b = (const V4*)%ss; for (int i = 0; i < 8; i++) { *a = *b; ++b; ++a; }'%(am,am),'u32 a = (u32)%sd; u32 b = (u32)%ss; for (int i = 0; i < 8; i++) { *(V4*)a = *(const V4*)b; a += 16; b += 16; }'%(am,am),'const V4* b = (const V4*)%ss; V4* a = (V4*)%sd; for (int i = 0; i < N; i += 16) { *a++ = *b++; }'%(am,am),'const V4* b = (const V4*)%ss; V4* a = (V4*)%sd; for (int i = 0; i < N; i += 16) { *a = *b; b++; a++; }'%(am,am)):
      N.append('static inline void cp(%s) { %s } '%(t,b))
  calls=[]
  for q in ('cp<128>(&o, &i);',): calls=['cp<128>(o, i);','o = i;']
  sw='switch (i.m_0)'
  R(a,[(old,N),('cp<128>(&o, &i);',calls),(sw,['J& i2 = i; switch (i2.m_0)','J* i2 = &i; switch (i2->m_0)'])],show=500)
