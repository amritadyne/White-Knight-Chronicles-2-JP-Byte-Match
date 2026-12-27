exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
X='f(p + 1, s + 1)'
O=[]
Q=['if (*s) { r = 1; if (!X) r = 0; } else r = 0; break;','r = 0; if (*s && X) r = 1; break;','if (!*s || !X) r = 0; else r = 1; break;','r = *s && X; break;']
D=['if (*s == c) { r = 1; if (!X) r = 0; } else r = 0; break;','r = 0; if (*s == c && X) r = 1; break;','if (*s != c || !X) r = 0; else r = 1; break;','r = *s == c && X; break;']
for ty in ('bool','int','u8'):
 for a in ("case 0: r = *s == 0; break;",):
  for q in Q:
   for d in D:
    for al in ('r = f(p + 1, s) || (*s && f(p, s + 1)); break;',):
     for cc in ('char c = *p; ',''):
      for rt in ('return r;',):
       O.append((cc+'%s r; switch (c) { %s case \'*\': %s case \'?\': %s default: %s } %s'%(ty,a,al,q,d,rt)).replace('X',X))
O=[o if 'char c' in o else o.replace('(c)','(*p)').replace('== c','== *p').replace('!= c','!= *p') for o in O]
O2=[]
for o in O: O2.append(o); O2.append(o.replace(' int r;',' int r = 0;').replace(' bool r;',' bool r = false;').replace('r = 0; if','if'))
G('00aa4904','const char* p, const char* s','PKcS0_',O2,'int',w=900)
sc,D_=bat.score('00aa4904',['#include "wkc2.h"\nint f(const char* p, const char* s) { %s }\n// as ._Z1fPKcS0_ 00aa4904\n'%b for b in O2]); print(sc)
