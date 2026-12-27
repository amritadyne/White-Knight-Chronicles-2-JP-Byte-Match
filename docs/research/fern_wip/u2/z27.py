exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z26.py').read(); exec(t[t.index("H=DL+'''struct Fo"):t.index("O=[]\ne1")]); exec(t[t.index("e1="):t.index("for c in ('if (n->m_304")])
e1=e1
O=[]
F='fn_00a95398(n->m_18, n->m_20, &o)'
for m in ('int r = F; if (r) { 1 } else { 2 }','if (F != 0) { 1 } else { 2 }','if (!F) { 2 } else { 1 }','if (F) { 1 goto L; } 2 L:;','if (F) goto a; 2 goto L; a: 1 L:;','if (!F) goto a; 1 goto L; a: 2 L:;','bool r = F; if (r) { 1 } else { 2 }','if (F == 1) { 1 } else { 2 }','int r = F; if (r) { 1 } if (!r) { 2 }','switch (F) { case 0: 2 break; default: 1 break; }','if (F > 0) { 1 } else { 2 }','if (__builtin_expect(F != 0, 1)) { 1 } else { 2 }','if (__builtin_expect(F != 0, 0)) { 1 } else { 2 }'):
 m=m.replace('F',F).replace(' 1 ',' '+e1+' ').replace(' 2 ',' '+e2+' ').replace('= 1)','= 1)')
 for f0 in ('stub_00aa39cc((Nt*)n_)',):
  for pre in ('Nt* n = (Nt*)n_;',):
   for st in ('n->m_12 = (n->m_12 | 128) & ~98;',):
    O.append((H,pre+' if (n->m_304 < 0 || n->m_308 < 0 || n->m_312 < 0 || !fn_00a81250(n->m_308)) return; Fo* o; '+m+' '+f0+'; fn_00a92520(); '+st+' fn_00a91634();'))
G('00aa41f8','void* n_','Pv',O,w=700)
sc,D=bat.score('00aa41f8',['#include "wkc2.h"\n'+h+'void f(void* n_) { %s }\n// as ._Z1fPv 00aa41f8\n'%b for h,b in O]); print(sc)
H=''
O=[]
X='f(p + 1, s + 1)'
for q in ('if (*s == 0) { r = 0; break; } r = !(X == 0); break;','r = !(*s == 0 || X == 0); break;','r = !(*s == 0 || !X); break;','r = (*s != 0) & 0; if (*s) r = X == 0 ? 0 : 1; break;','r = *s && !(X == 0); break;','r = *s ? !(X == 0) : 0; break;'):
 for d in ('if (*s != c) { r = 0; break; } r = !(X == 0); break;','r = !(*s != c || X == 0); break;','r = !(*s != c || !X); break;','r = *s == c && !(X == 0); break;','r = *s == c ? !(X == 0) : 0; break;'):
  for ty in ('int','bool'):
   for al in ('r = f(p + 1, s) || (*s && f(p, s + 1)); break;',):
    O.append(('%s r; char c = *p; switch (c) { case 0: r = *s == 0; break; case \'*\': %s case \'?\': %s default: %s } return r;'%(ty,al,q,d)).replace('X',X))
G('00aa4904','const char* p, const char* s','PKcS0_',O,'int',w=900)
sc,D=bat.score('00aa4904',['#include "wkc2.h"\nint f(const char* p, const char* s) { %s }\n// as ._Z1fPKcS0_ 00aa4904\n'%b for b in O]); print(sc)
