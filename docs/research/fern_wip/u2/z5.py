exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H0='typedef long long s64; struct Mt { int m_0, z; char m_8[24]; }; struct Gs { char z[304]; Mt m_304; };\nextern "C" void fn_0105b1c8(void*);\n'
O=[]
for g in ('extern "C" { extern Gs g_01537780_; }\n',):
  for x in ('__builtin_memset(m, 0, 32);','s64* p = (s64*)m; p[3] = 0; p[0] = 0; p[1] = 0; p[2] = 0;','s64* p = (s64*)m; p[0] = 0; p[1] = 0; p[2] = 0; p[3] = 0;','*m = z0;'):
   for pr in ('Mt* m','Mt& mm'):
    fx='static inline void fi(%s) { %sif (m->m_0) { fn_0105b1c8(m->m_8); %s } }\n'%(pr,'Mt* m = &mm; ' if 'mm' in pr else '',x)
    O.append((H0+'static const Mt z0 = {0};\n'+fx+g,'fi(%sg_01537780_.m_304);'%('&' if 'mm' not in pr else '')))
    O.append((H0+'static const Mt z0 = {0};\n'+g,'Mt* m = &g_01537780_.m_304; if (g_01537780_.m_304.m_0) { fn_0105b1c8(g_01537780_.m_304.m_8); %s }'%x))

O2=list(O)
for h,b in O2:
  O.append((h.replace('extern "C" { extern Gs g_01537780_; }','extern "C" { extern Gs g_01537780_[]; }'),b.replace('g_01537780_.','g_01537780_->')))
  O.append((h,'Gs* g = &g_01537780_; '+b.replace('g_01537780_.','g->')))
  O.append((h,b.replace('if (g_01537780_.m_304.m_0)','if (m->m_0)').replace('fn_0105b1c8(g_01537780_.m_304.m_8)','fn_0105b1c8(m->m_8)')))
s=['#include "wkc2.h"\n'+h+'void f() { %s }\n// as ._Z1fv 00a92888\n'%b for h,b in O]
sc,D=bat.score('00a92888',s); z=sorted((x,i) for i,x in enumerate(sc)); print(z[:8]); i=z[0][1]; print(s[i]); bat.show('00a92888',D[i],900)
