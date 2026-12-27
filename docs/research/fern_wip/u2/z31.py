exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
X='f(p + 1, s + 1)'
O=[]
C={'0':'case 0: r = *s == 0; break; ','s':"case '*': r = f(p + 1, s) || (*s && f(p, s + 1)); break; ",'q':"case '?': if (!*s || !X) r = 0; else r = 1; break; ",'d':"default: if (*s != c || !X) r = 0; else r = 1; break; "}
C2=dict(C); C2['q']="case '?': if (!*s || !X) return 0; return 1; "; C2['d']="default: if (*s != c || !X) return 0; return 1; "
C3=dict(C); C3['q']="case '?': if (!*s || !X) return false; r = true; break; "; C3['d']="default: if (*s != c || !X) return false; r = true; break; "
C4=dict(C); C4['0']="case 0: return *s == 0; "
C5=dict(C); C5['s']="case '*': return f(p + 1, s) || (*s && f(p, s + 1)); "
C6=dict(C5); C6['0']=C4['0']
for c in (C,C2,C3,C4,C5,C6):
 for o in itertools.permutations('0sqd'):
  O.append(('char c = *p; bool r; switch (c) { %s } return r;'%''.join(c[k] for k in o)).replace('X',X))
G('00aa4904','const char* p, const char* s','PKcS0_',O,'int',w=900)
sc,D_=bat.score('00aa4904',['#include "wkc2.h"\nint f(const char* p, const char* s) { %s }\n// as ._Z1fPKcS0_ 00aa4904\n'%b for b in O]); print(sc)
t=open(S+'/u2/z30.py').read(); exec(t[t.index("LN='''"):t.index("O=[]\nSR")])
O=[]
for gd in (0,1):
 for ad in AD:
  for ty in ('int','bool','void*','s64','u8'):
   for tst in ('a','a != 0','a > 0'):
    if ty=='void*' and '>' in tst: continue
    for rf in (0,1):
     b='Sn* s = fn_00a93b0c(h, "Close"); if (s) { s->m_16 = 1; fn_00aa3420(h, 0); fn_00a96098(h, 1); fn_00a92520(); rm(s); s->m_12 = 0; T a = (T)s->m_112; ad(&g_01538a80_.m_28, s); if (s->m_120) g_01538a80_.m_64--; if (Q) { g_01538a80_.m_72--; fn_00a964e4(); } if (g_01538a80_.m_64 <= 0 && g_01538a80_.m_68 <= 0) fn_00aa0490(0); fn_00a91634(); if (Q) fn_00a9f28c(1); }'.replace('Q',tst).replace('(T)','' if ty=='void*' else '(int)').replace('T a',ty+' a').replace('rm(s); s->m_12 = 0;','Ln* n = s->n; s->m_12 = 0; if (s != n) { n->p = s->p; s->p->n = n; s->p = s; s->n = s; }' if rf else 'rm(s); s->m_12 = 0;')
     sn=SN.replace('extern Gc g_01538a80_; ','').replace('extern "C"','Gc g_01538a80_;\nextern "C"') if gd else SN
     O.append((LN+ad+sn.replace('void* m_112','int m_112') if ty!='void*' else LN+ad+sn,b))
G('00a96658','int h','i',O,w=1200)
sc,D=bat.score('00a96658',['#include "wkc2.h"\n'+h+'void f(int h) { %s }\n// as ._Z1fi 00a96658\n'%b for h,b in O]); print(sc)
