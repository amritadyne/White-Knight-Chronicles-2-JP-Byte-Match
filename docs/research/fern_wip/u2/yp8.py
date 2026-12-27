from alt import *
import itertools
s=src('00b0055c'); V=[]; run('00b0055c',[s],100)
m=re.search(r'int q = p->m_132\+\+;.*?\*w = q;',s); print(m[0]); print(s[-700:])
Q=['int q = p->m_132++;','u32 q = p->m_132++;','int q = p->m_132; p->m_132 = q + 1;','u16 q = p->m_132++;']
G=['Rg g = { 15, g_0141c66a_[15] }; p->e[q] = g;','Rg g; g.a = 15; g.b = g_0141c66a_[15]; p->e[q] = g;','Rg g; g.b = g_0141c66a_[15]; g.a = 15; p->e[q] = g;','p->e[q].a = 15; p->e[q].b = g_0141c66a_[15];','Rg* g = &p->e[q]; g->a = 15; g->b = g_0141c66a_[15];','p->e[q].b = g_0141c66a_[15]; p->e[q].a = 15;','u16 y = g_0141c66a_[15]; p->e[q].a = 15; p->e[q].b = y;','u16 y = g_0141c66a_[15]; Rg g = { 15, y }; p->e[q] = g;','const u16* t = g_0141c66a_; p->e[q].a = 15; p->e[q].b = t[15];','int n = 15; Rg g = { n, g_0141c66a_[n] }; p->e[q] = g;']
E=['*w = q;','*w = (u16)q;']
E2=['i = (u16)q;','i = *w;','i = q & 0xffff;']
for q,g,e in itertools.product(Q,G,E): V.append(s.replace(m[0],' '.join((q,g,e))))
for q,g in itertools.product(Q[:1],G): V.append(s.replace(m[0],' '.join((q,'*w = q;',g))))
run('00b0055c',V,300)
V=[]
for sg in ('u8','int','u32'):
  for sw in ('if (m == 0x8007) return 1; if (m == 0x8008) return 2; if (m == 0x800a) return 3; if (m == 0x800b) return 4; return 0;',):
    V.append(re.sub(r'static inline \w+ fl\(int m\) \{.*?return 0; \}','static inline %s fl(int m) { %s }'%(sg,sw),s))
for x in ('extern u8 g_0141c66a_[][2];|*(u16*)g_0141c66a_[15]','extern Rg g_0141c66a_[];|g_0141c66a_[7].b','struct Gx { char z[30]; u16 m_30; }; extern Gx g_0141c66a_;|g_0141c66a_.m_30','struct Gx { u16 z[15]; u16 m_30; }; extern Gx g_0141c66a_;|g_0141c66a_.m_30','extern const u16 g_0141c66a_[];|g_0141c66a_[15]'):
  a,b=x.split('|'); V.append(s.replace('extern u16 g_0141c66a_[];',a).replace('g_0141c66a_[15]',b).replace('extern "C" { struct','extern "C" { struct'))
run('00b0055c',V,300)
