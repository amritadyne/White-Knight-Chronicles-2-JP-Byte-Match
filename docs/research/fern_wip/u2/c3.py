import os,re
t=open(os.environ['S']+'/u2/c2.py').read(); t=t[:t.index('O=[]\nfor dd')]
exec(t)
t=open(os.environ['S']+'/u2/c2.py').read()
t=t[t.index('O=[]\nfor dd'):t.index('O=[]\nfor off')].replace("u32 t; ","u32 t[10]; ").replace("u32 t[1]","u32 t[9]").replace("'&t'","'t'").replace('&t,','t,').replace("'t' if 't[1]' in dd else 't'","'t'")
t=t.replace("(char*)p + 21","(char*)&p->m_28 + 21-28")
exec(t)
H=H0.replace("struct Tf { u32 z[14];","struct Fa { u32 (*f)(void*); }; struct Fb { int (*f)(void*, u32, void*, u32**); };\nstruct Tf { u32 z0[4]; const Fb* m_16; u32 z[9];").replace("const void*); };","const void*); const Fa* m_60; };")
def fn(o,sz,x):
    q='((u32*)p)[%d]'
    O=[]
    for dc in ['u32 t[10]; Ob* d = 0; Ob* e = 0;','Ob* d = 0; Ob* e = 0; u32 t[10];']:
     for pre in ['if (p->m_24 == 0) { if (fn_00a2c72c((char*)p + O1) != 0) p->m_24 = -987; fn_00a5a668((char*)p + O1); }','if (p->m_24 == 0) { void* w = (char*)p + O1; if (fn_00a2c72c(w) != 0) p->m_24 = -987; fn_00a5a668(w); }']:
      for br in ['if (IQ != 5) { if (e) e->m_148 = 0; g_y.f(a, p, p, (char*)p + 24, 1, 0); } else { ELS }','if (IQ == 5) { ELS } else { if (e) e->m_148 = 0; g_y.f(a, p, p, (char*)p + 24, 1, 0); }']:
        els='g_y.f(a, p, p, (char*)p + 24, 0, 0); if (e->m_148 != 0) { u32* q; if (g_y.m_16->f((char*)e + 112, g_y.m_60->f((char*)p + O2), a, &q) == 0) { q[13] = e->m_148; fn_00bc8580((char*)e + 156, (char*)p + O2, SZ); } }'
        b=dc+' '+pre+' fn_00a59fdc(a, t, &d, &e, 0); e->m_100 = IP; '+br.replace('ELS',els)+' return RT;'
        b=b.replace('O1',str(x+68)).replace('O2','32' if x else str(x)).replace('SZ',str(196)).replace('IQ',q%(6+x//4)).replace('IP',q%(7+x//4)).replace('RT',str(196+x))
        O.append(b)
    return O
mk1('00a6c614',fn(0,0,32)); mk1('00a6c860',fn(0,0,0))
