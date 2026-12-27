exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H=DL+'''struct Fo { int z[2]; int m_8; }; struct Nt { int z[3]; int m_12; s16 z1; s16 m_18; int m_20; char z2[280]; int m_304, m_308, m_312; }; extern "C" { int fn_00a81250(int); int fn_00a95398(int, int, Fo**); void fn_00a92520(); void fn_00a91634(); }
'''+stub('void','stub_00aa39cc','Nt*')
O=[]
e1=EE('sgxsndnote.c',665,'failed to file stream file (%s,%d)\\n','o->m_8','n->m_20'); e2=EE('sgxsndnote.c',669,'failed to file stream file (%d,%d)\\n','n->m_18','n->m_20')
for c in ('if (n->m_304 < 0 || n->m_308 < 0 || n->m_312 < 0 || !fn_00a81250(n->m_308)) return;','if (n->m_304 < 0) return; if (n->m_308 < 0) return; if (n->m_312 < 0) return; if (!fn_00a81250(n->m_308)) return;'):
 for m in ('if (fn_00a95398(n->m_18, n->m_20, &o)) { %s } else { %s }'%(e1,e2),'if (fn_00a95398(n->m_18, n->m_20, &o) == 0) { %s } else { %s }'%(e2,e1)):
  for st in ('n->m_12 = (n->m_12 | 128) & ~98;','n->m_12 |= 128; n->m_12 &= ~98;'):
   for q in (0,1):
    b=c+' Fo* o; '+m+' stub_00aa39cc(%s); fn_00a92520(); '%('n' if q==0 else 'N')+st+' fn_00a91634();'
    O.append((H,b.replace('(N)','((Nt*)n_)')))
G('00aa41f8','Nt* n','P2Nt',[(h,b.replace('(Nt*)n_','n')) for h,b in O],w=700)
G('00aa41f8','void* n_','Pv',[(h,'Nt* n = (Nt*)n_; '+b) for h,b in O],w=700)
H='struct Nt { char z[34]; s16 m_34; char z2[272]; int m_308, m_312; }; extern "C" { int fn_00a79a6c(int); int fn_00a7a020(int); void fn_00a813d0(int, int); int fn_00a81078(int); int fn_00a79d60(int); void* fn_00a80fa4(int); void fn_00a7a824(int, void*, int); void fn_00a80ec0(int, int); int fn_00a81310(int); void fn_00a79b20(int); }\nstatic inline int mn(int a, int b) { return a < b ? a : b; }\n'
O=[]
for ii in ('if (fn_00a79a6c(n->m_34) == 0 && fn_00a7a020(n->m_34)) fn_00a813d0(n->m_308, 0);','if (!fn_00a79a6c(n->m_34)) { if (fn_00a7a020(n->m_34)) fn_00a813d0(n->m_308, 0); }'):
 for m in ('int a = fn_00a81078(h); if (a >= fn_00a79d60(g)) a = fn_00a79d60(g);','int a = fn_00a81078(h); a = a < fn_00a79d60(g) ? a : fn_00a79d60(g);','int q = fn_00a81078(h); int a = q < fn_00a79d60(g) ? q : fn_00a79d60(g);'):
  for l in ('for (;;) { %s if (a <= 0) break; fn_00a7a824(g, fn_00a80fa4(h), a); fn_00a80ec0(h, a); if (fn_00a81310(h)) break; }','do { %s if (a <= 0) break; fn_00a7a824(g, fn_00a80fa4(h), a); fn_00a80ec0(h, a); } while (!fn_00a81310(h));'):
   for g in ('int h = n->m_308, g = n->m_312;','int g = n->m_312, h = n->m_308;'):
    O.append((H,g+' '+ii+' '+l%m+' if (fn_00a81310(h)) fn_00a79b20(g);'))
G('00aa4354','int z0, Nt* n','iP2Nt',O,w=900)
H=''
O=[]
for c in ('*p','p[0]'):
 for r in ('bool','int'):
  for cs in ("case 0: return *s == 0; case '*': return f(p + 1, s) || (*s && f(p, s + 1)); case '?': return *s && f(p + 1, s + 1); default: return *s == *p && f(p + 1, s + 1);","case '*': return f(p + 1, s) || (*s && f(p, s + 1)); case '?': return *s && f(p + 1, s + 1); case 0: return *s == 0; default: return *s == *p && f(p + 1, s + 1);","case 0: return !*s; case '*': if (f(p + 1, s)) return true; return *s && f(p, s + 1); case '?': return *s != 0 && f(p + 1, s + 1); default: return *p == *s && f(p + 1, s + 1);","case 0: return *s == 0; case '*': return f(p + 1, s) || (*s != 0 && f(p, s + 1)); case '?': if (*s == 0) return false; return f(p + 1, s + 1); default: if (*s != *p) return false; return f(p + 1, s + 1);","case 0: return *s == 0; case '*': return f(p + 1, s) || (*s != 0 && f(p, s + 1)); case '?': if (*s == 0) return false; return f(p + 1, s + 1) != 0; default: if (*s != *p) return false; return f(p + 1, s + 1) != 0;"):
   O.append('switch (%s) { %s }'%(c,cs))
   O.append('char c = %s; switch (c) { %s }'%(c,cs.replace('*s == *p','*s == c').replace('*p == *s','c == *s').replace('*s != *p','*s != c')))
G('00aa4904','const char* p, const char* s','PKcS0_',O,'int',w=900)
