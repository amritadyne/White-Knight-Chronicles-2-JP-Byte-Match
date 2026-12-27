from alt import *
s=src('00abf6c4'); sig=re.search(r'\nvoid\* f\(.*?\)',s)[0]
V=[]
for ks in ('u8 k','bool k','s8 k','u32 k'):
  V.append(s.replace(sig,sig.replace('int k',ks)))
V+=[v.replace('e->m_16 == k','k == e->m_16').replace('p->m_396[i].m_16 == k','k == p->m_396[i].m_16') for v in V+[s]]
V+=[s.replace(sig,sig.replace('int k',ks)).replace('u8 m_16','bool m_16') for ks in ('u8 k','bool k','int k')]
V+=[s.replace('i = -1; continue;','i = -1;')]
run('00abf6c4',V,500)
s=src('00ac76c') if 0 else src('00ac076c'); V=[]
b='for (int i = 0; i < 3; i++) {'
for x in ('for (u32 i = 0; i < 3; i++) {','for (int i = 0; i != 3; i++) {','for (int i = 0; i <= 2; i++) {'): V.append(s.replace(b,x))
V.append(re.sub(r'\bint i = 0; i < 3; i\+\+\) \{ ',r'int i = 0; i < 3; i++) { Sl* e = p->m_396 + i; ',s).replace('p->m_396[i].','e->'))
V.append(s.replace('p->m_396[i].','(i + p->m_396)->')); V.append(s.replace('p->m_396[i].','i[p->m_396].'))
V.append(re.sub(r'void f\(Da\* p\) \{',r'void f(Da* p) { Sl* z = p->m_396; ',s).replace('p->m_396[i].','z[i].'))
run('00ac076c',V,500)
s=src('00ac15ec'); V=[]
a='p->vt = &g_01365f98_;'
V=[s.replace(a,'Da* q = p; '+a),s.replace(a,'const Vt* v = &g_01365f98_; p->vt = v;'),s.replace(a,'Da* q = p; q->vt = &g_01365f98_;')]
V+=[s.replace('extern const Vt g_01365f98_;','extern Vt g_01365f98_;')]
d=re.search(r'\nstatic inline void dp\(',s)
V+=[s.replace(' void f(','').replace('\nvoid f(Da* p) {','\nstatic inline void sv(Da* p) { p->vt = &g_01365f98_; }\nvoid f(Da* p) {').replace(a,'sv(p);',1) if 0 else s.replace('\nvoid f(Da* p) { '+a,'\nstatic inline void sv(Da* p) { p->vt = &g_01365f98_; }\nvoid f(Da* p) { sv(p);')]
run('00ac15ec',V,400)
