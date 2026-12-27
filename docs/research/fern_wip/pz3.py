import pz2
from pz2 import *
h=h.replace('@RT f(const char* s, char* d) { char* p = d; char* e = d + 256;','static inline bool rt(char* d, char*& p) { if (p == d) return false; while (--p > d && *p != \'/\') ; return true; }\n@RT f(@SG) { @V')
h=h[:h.index('@CC c =')]+'@LP\n@Z\n}\n'
B='if (@SX) { @D } else { @P } nx: if (unlikely(p >= e)) return false;'
o1.update(SG=['const char* s, char* const d','const char* s, char* d','const char* a, char* d'],V=['char* p = d; char* e = p + 256;','char* p = d; char* e = d + 256;','char* p = d; char* const e = d + 256;'],
 P=['*p++ = c;','*p = c; p++;'],
 LP=['@CC c = \'/\'; do { '+B+' } while ((c = *s++) != 0);','@CC c = \'/\'; for (;;) { '+B+' c = *s; if (c == 0) break; s++; }','@CC c = \'/\'; while (true) { '+B+' if ((c = *s) == 0) break; s++; }','@CC c = \'/\'; const char* q = s; do { '+B.replace('@D','@DQ')+' } while ((c = *q++) != 0);','@CC c = \'/\'; const char* q = s; for (;;) { '+B.replace('@D','@DQ')+' c = *q; if (c == 0) break; q++; }'])
o1['SG'].pop()
Ds=[]
for l in ('unlikely','likely',''):
  for x in ('*s == \'.\'',):
   Ds+=['''if (!se(*s)) { if (likely(*s != '.')) *p++ = '/'; else if (@l(se(s[1]))) s++; else if (s[1] == '.' && se(s[2])) { s += 2; @UP } else *p++ = '/'; }'''.replace('@l',l),
   '''if (!se(*s)) { if (unlikely(*s == '.')) { if (@l(se(s[1]))) { s++; goto nx; } if (s[1] == '.' && se(s[2])) { s += 2; @UP goto nx; } } *p++ = '/'; }'''.replace('@l',l),
   '''if (likely(!se(*s))) { if (unlikely(*s == '.')) { if (@l(se(s[1]))) { s++; goto nx; } if (s[1] == '.' && se(s[2])) { s += 2; @UP goto nx; } } *p++ = '/'; }'''.replace('@l',l),
   '''if (unlikely(se(*s))) goto nx; if (unlikely(*s == '.')) { if (@l(se(s[1]))) { s++; goto nx; } if (s[1] == '.' && se(s[2])) { s += 2; @UP goto nx; } } *p++ = '/';'''.replace('@l',l),
   '''if (likely(!se(*s))) { if (likely(*s != '.')) *p++ = '/'; else if (@l(se(s[1]))) s++; else if (s[1] == '.' && se(s[2])) { s += 2; @UP } else *p++ = '/'; }'''.replace('@l',l)]
o1['D']=Ds
U=o1['UP']; o1['UP']=U+['if (!rt(d, p)) return false;']+[u.replace('p == d','d == p') for u in U]+['if (p == d) return false; for (;;) { p--; if (p <= d || *p == \'/\') break; }',"if (p == d) return false; p--; while (p > d && *p != '/') p--;","if (p == d) return false; for (--p; p > d; --p) if (*p == '/') break;","if (p == d) return false; for (--p; p > d && *p != '/'; --p) ;"]
import re
def g3(c):
    s=h; dq=re.sub(r'\bs\b','q',c['D'])
    for k in ('RT','SG','V','T','LP'): s=s.replace('@'+k,c[k])
    s=s.replace('@DQ',dq)
    for k in ('CC','D','P','Z','UP','SX','S1','SE','AL','CT'): s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o1,g3,100)
