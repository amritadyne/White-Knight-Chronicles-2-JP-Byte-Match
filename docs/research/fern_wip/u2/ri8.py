from rf1 import *
import itertools
s=open(S+'/tym/p4_00b32018.cpp').read()
s=s.replace('u32 p) { return p; }','void* p) { return p; }')
P=['b->m_10 = m_0;','b->m_44 = this;','b->m_12 = n;','m_16++;','m_20 += n;']; B=' '.join(P); assert B in s
V=[s.replace(B,' '.join(p)) for p in itertools.permutations(P)]
V+=[v.replace('m_16++; ','').replace('m_20 += n;','m_16 = m_16 + 1; m_20 = m_20 + n;') for v in V[:24]]
V+=[s.replace(B,'b->m_10 = m_0; b->m_12 = n; u32 c = m_16; m_20 += n; b->m_44 = this; m_16 = c + 1;'),s.replace(B,'b->m_12 = n; u32 c = m_16; b->m_10 = m_0; m_20 += n; b->m_44 = this; m_16 = c + 1;'),s.replace(B,'b->m_12 = n; b->m_10 = m_0; u32 c = m_16 + 1, d = m_20 + n; m_20 = d; b->m_44 = this; m_16 = c;')]
try2('00b32018',V)
s=open(S+'/best/00b2ee00.cpp').read(); V=[]
s=s.replace('extern G g __asm__("lbl_G");','\nG g_01550498_;\n').replace('u8 i','II i')
for a in ('&g_01550498_.e[i]','b2(&g_01550498_.z, i)','g_01550498_.e + i','bb(g_01550498_.e, i)'):
 for t,m in (('u8','h'),('u32','j'),('int','i')): V.append(s.replace('b2(&g.z, i);',a+';').replace('II i',t+' i').replace('void f(u32 a, %s i'%t,'void f(u32 a, u32 i').replace('_Z1fjjjj','_Z1fjjjj'))
g3('00b2ee00',V,500,['-O2'],'u2')
