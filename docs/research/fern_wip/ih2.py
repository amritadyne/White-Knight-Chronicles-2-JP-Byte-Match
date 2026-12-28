from ih1 import *
AI='__attribute__((always_inline)) '
b=t.replace('static inline void fr(','static inline '+AI+'void fr(').replace('static inline void fe(','static inline '+AI+'void fe(')
J=[(b,'0'),(b.replace('struct Ca { const void* a; const void* b;','struct Ca { const void* a; const void* b; int c;'),'c3'),(b.replace('struct Ca { const void* a; const void* b;','struct Ca { const void* a; const void* b; int c, d;'),'c4')]
for n,x in (('u32g','bool has(const void* k) const { return !(fnd(k) > h); }'),): J.append((b.replace('bool has(const void* k) const { return fnd(k) <= h; }',x),n))
J.append((b.replace('El& e) {','El& e) {').replace('{ fr(m_0[i]); m_0[i].m.~Pm(); }','{ El& z = m_0[i]; fr(z); m_0[i].m.~Pm(); }'),'z'))
J.append((b.replace('const Ca& c, const char* n','const void* c, const char* n').replace('h(c,','h(&c,'),'ptr'))
init('00d191a0',b); ev(J,out='hp/ih2'); s=open(S+'/hp/ih2.cpp').read(); show(s,w=170)
