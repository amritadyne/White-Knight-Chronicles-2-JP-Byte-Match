exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z26.py').read(); exec(t[t.index("H=DL+'''struct Fo"):t.index("G('00aa41f8','Nt* n'")])
O=[(h.replace('int fn_00a95398','%s fn_00a95398'%ty),b.replace('(Nt*)n_','n')) for h,b in O for ty in ('void*','Fo*')]
G('00aa41f8','Nt* n','P2Nt',O,w=700)
X='f(p + 1, s + 1)'
O=[]
A=["case 0: r = *s == 0; break;","case 0: r = !*s; break;"]
for a in A:
 for q in ('if (*s) { r = 1; if (!X) r = 0; } else r = 0; break;','r = 0; if (*s) if (X) r = 1; break;','r = 0; if (*s && X) r = 1; break;','if (!*s) { r = 0; break; } r = 1; if (!X) r = 0; break;','if (!*s || !X) r = 0; else r = 1; break;','if (*s && X) r = 1; else r = 0; break;'):
  for d in ('if (*s == c) { r = 1; if (!X) r = 0; } else r = 0; break;','r = 0; if (*s == c) if (X) r = 1; break;','r = 0; if (*s == c && X) r = 1; break;','if (*s != c) { r = 0; break; } r = 1; if (!X) r = 0; break;','if (*s != c || !X) r = 0; else r = 1; break;','if (*s == c && X) r = 1; else r = 0; break;'):
   for al in ('r = f(p + 1, s) || (*s && f(p, s + 1)); break;',):
    O.append(('char c = *p; int r; switch (c) { %s case \'*\': %s case \'?\': %s default: %s } return r;'%(a,al,q,d)).replace('X',X))
G('00aa4904','const char* p, const char* s','PKcS0_',O,'int',w=900)
# inline-wrapped bool versions
O=[]
for r in ('bool','int'):
 for d in ("case '?': return *s && f(p + 1, s + 1); default: return *s == c && f(p + 1, s + 1);","case '?': return !(!*s || !f(p + 1, s + 1)); default: return !(*s != c || !f(p + 1, s + 1));","case '?': if (*s == 0) return false; return f(p + 1, s + 1) != 0; default: if (*s != c) return false; return f(p + 1, s + 1) != 0;"):
  for w in ('return g(p, s);','int r = g(p, s); return r;','return g(p, s) ? 1 : 0;','return g(p, s) != 0;'):
   O.append(("int f(const char*, const char*);\nstatic inline %s g(const char* p, const char* s) { char c = *p; switch (c) { case 0: return *s == 0; case '*': return f(p + 1, s) || (*s && f(p, s + 1)); %s } }\n"%(r,d),w))
G('00aa4904','const char* p, const char* s','PKcS0_',O,'int',w=900)
