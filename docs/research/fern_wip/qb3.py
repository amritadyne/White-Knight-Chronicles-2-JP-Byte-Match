import re,random,os
from pw1 import *
F.clear(); a='00ad5620'
s=re.sub(r'\n// as.*','',open(S+'/keep/bat_00ad5620.cpp').read())
pre=s[:s.rindex('void f(T* t) {')]+'''struct Ls { Op* h; Ls() : h(0) {} void ps(Op* o) { o->nx = h; h = o; } bool e() const { return h == 0; } };
struct Bs { Op** p; s64 d; Bs() : p(0), d(0) {} void set(Op** q, s64 e) { p = q; d = e; } }; struct Bt { s64 d; Op** p; Bt() : d(0), p(0) {} void set(Op** q, s64 e) { p = q; d = e; } };
struct Bp { Op** p; Bp() : p(0) {} };
'''
s=''
L=[]
for bt,bi,bp,bd,bs in (('Bs b;','','b.p','b.d','b.set(pp, d);'),('Bt b;','','b.p','b.d','b.set(pp, d);'),('Op** best = 0;','s64 bd = 0;','best','bd','{ best = pp; bd = d; }'),('Bp b;','s64 bd = 0;','b.p','bd','{ b.p = pp; bd = d; }'),('s64 bd = 0;','Op** best = 0;','best','bd','{ best = pp; bd = d; }')):
  for ci,cs,cz,cc in (('Ls can;','can.ps(o);','can.e()','can.h'),('Op* can = 0;','{ o->nx = can; can = o; }','can == 0','can'),('Op* can[1] = { 0 };','{ o->nx = can[0]; can[0] = o; }','can[0] == 0','can[0]')):
    for od in range(5):
      for z in ('bool z = %s;'%cz,):
        N='s8 pri = -128; u32 cnt = 0; '; M='s64 tm = t->a512 + t->a496; '
        I=[bt+bi+ci+N+M, ci+bt+bi+N+M, N+M+bt+bi+ci, M+N+ci+bt+bi, bt+N+M+bi+ci][od]
        for pl in (0,1):
          A='int n = t->al->n; u8* buf = (u8*)__builtin_alloca(n); fn_00bc8580(buf, t->p, n); '
          for hx in ('Op** const hd = &t->q; Op** pp = hd;','Op** pp = &t->q; Op** const hd = pp;'):
            for cmp_ in ('pri != old || %s < d || hd == %s'%(bd,bp),):
              L.append(pre+'void f(T* t) { '+(I+' '+A if pl else A+I)+' '+hx+' while (*pp) { Op* o; while (likely((o = *pp) != 0) && unlikely((0x200 & o->st) != 0)) { *pp = o->nx; '+cs+' } if (unlikely(o == 0)) break; s8 old = pri; if (fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) { s64 d = tm - (*pp)->dl; if ('+cmp_+') '+bs+' } { Op* w = *pp; w->tm = tm; pp = &w->nx; } } '+z+' if (%s != hd && %s != 0) fn_00ad0674(t, tk(%s)); if (unlikely(!z)) fn_00ad54e4(t, %s); }'%(bp,bp,bp,cc))
print(len(L)); add(a,L); run(600)
