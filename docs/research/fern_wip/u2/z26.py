exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H=DL+'''struct Fo { int z[2]; u32 m_8; }; struct Nt { int z[3]; int m_12; s16 z1; s16 m_18; int m_20; char z2[280]; int m_304, m_308, m_312; }; extern "C" { int fn_00a81250(int); int fn_00a95398(int, int, Fo**); void fn_00a92520(); void fn_00a91634(); }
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
G('00aa41f8','int n_','i',[(h,'Nt* n = (Nt*)n_; '+b) for h,b in O],w=700)
G('00aa41f8','void* n_','Pv',[(h,'Nt* n = (Nt*)n_; '+b) for h,b in O],w=700)
H='struct Nt { char z[34]; s16 m_34; char z2[272]; int m_308, m_312; }; extern "C" { int fn_00a79a6c(int); int fn_00a7a020(int); void fn_00a813d0(int, int); int fn_00a81078(int); int fn_00a79d60(int); void* fn_00a80fa4(int); void fn_00a7a824(int, void*, int); void fn_00a80ec0(int, int); int fn_00a81310(int); void fn_00a79b20(int); }\nstatic inline int mn(int a, int b) { return a < b ? a : b; }\n'
O=[]
for ii in ('if (fn_00a79a6c(n->m_34) == 0 && fn_00a7a020(n->m_34)) fn_00a813d0(n->m_308, 0);','if (!fn_00a79a6c(n->m_34)) { if (fn_00a7a020(n->m_34)) fn_00a813d0(n->m_308, 0); }'):
 for m in ('int a = fn_00a81078(h); if (a >= fn_00a79d60(g)) a = fn_00a79d60(g);','int a = fn_00a81078(h); a = a < fn_00a79d60(g) ? a : fn_00a79d60(g);','int q = fn_00a81078(h); int a = q < fn_00a79d60(g) ? q : fn_00a79d60(g);'):
  for l in ('for (;;) { %s if (a <= 0) break; fn_00a7a824(g, fn_00a80fa4(h), a); fn_00a80ec0(h, a); if (fn_00a81310(h)) break; }','do { %s if (a <= 0) break; fn_00a7a824(g, fn_00a80fa4(h), a); fn_00a80ec0(h, a); } while (!fn_00a81310(h));'):
   for g in ('int h = n->m_308, g = n->m_312;','int g = n->m_312, h = n->m_308;'):
    O.append((H,g+' '+ii+' '+l%m+' if (fn_00a81310(h)) fn_00a79b20(g);'))
G('00aa4354','int z0, int n_','ii',[(h,'Nt* n = (Nt*)n_; '+b) for h,b in O],w=900)
G('00aa4354','int z0, int n_','ii',[(h,b.replace('n->','((Nt*)n_)->')) for h,b in O],w=900)

O=[]
for c in ('*p','p[0]'):
  for cs in ("case 0: r = *s == 0; break; case '*': r = f(p + 1, s) || (*s && f(p, s + 1)); break; case '?': r = *s && f(p + 1, s + 1); break; default: r = *s == C && f(p + 1, s + 1); break;","case '*': r = f(p + 1, s) || (*s && f(p, s + 1)); break; case '?': r = *s && f(p + 1, s + 1); break; case 0: r = *s == 0; break; default: r = *s == C && f(p + 1, s + 1);","case 0: r = *s == 0; break; case '*': r = f(p + 1, s) || (*s && f(p, s + 1)); break; case '?': r = *s && f(p + 1, s + 1); break; default: r = C == *s && f(p + 1, s + 1); break;"):
   for ty in ('int','bool'):
    O.append('%s r; switch (%s) { %s } return r;'%(ty,c,cs.replace('C','*p')))
    O.append('%s r; char c = %s; switch (c) { %s } return r;'%(ty,c,cs.replace('C','c')))
O+=[b.replace('; break; default','; break; default').replace("f(p + 1, s) || (*s && f(p, s + 1))","f(p + 1, s) ? 1 : *s ? f(p, s + 1) != 0 : 0") for b in O]
G('00aa4904','const char* p, const char* s','PKcS0_',O,'int',w=900)
f=open(S+'/keep/hj_00a5caa8.cpp').read()
import re
O=[]
for ty in ('u64','s64'):
  g=f.replace('void* (*m_40)(u32);',ty+' (*m_40)(u32);')
  for a in ('void* a; u16','u32 a; u16'):
   for b in ('s.a = (X)g_01354468_.m_40(p->m_68); if (s.a == 0)','u64 q = g_01354468_.m_40(p->m_68); s.a = (X)q; if (q == 0)','u64 q = g_01354468_.m_40(p->m_68); if (q == 0) { return -21; } s.a = (X)q; if (0)','if ((s.a = (X)g_01354468_.m_40(p->m_68)) == 0)','if (!(s.a = (X)g_01354468_.m_40(p->m_68)))'):
    O.append(g.replace('void* a; u16',a).replace('s.a = g_01354468_.m_40(p->m_68); if (s.a == 0)',b.replace('X','void*' if 'void' in a else 'u32')))
s,D=bat.score('00a5caa8',O); print(s); i=s.index(min(s)); bat.show('00a5caa8',D[i],600)
if min(s)==0: open(S+'/gm/u2_00a5caa8.cpp','w').write(O[i])
