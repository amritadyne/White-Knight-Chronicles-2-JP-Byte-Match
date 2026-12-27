from gg import *
s=open(S+'/m291.body').read()
i=s.index("_df="); t=s[i:].split('\n'); 
t[0]=t[0].replace('struct SC { virtual ~SC() {} virtual void c0(); }','struct SC { virtual ~SC() {} virtual void c0(); virtual void c1(); virtual void c2(); }').replace('virtual void f0(); }','virtual void f0(); virtual void f1(); virtual void f2(); virtual void f3(); virtual void f4(); virtual void f5(); virtual void f6(); }')
i=s.index("for _a,_c in (('00f2b518'"); y=s[i:].split('\n')[:2]
y[1]=opt(y[1].rstrip(),'n',['m_size'])
y[1]=opt(y[1],'al',['return tls_m->al(1, 4);','void* p = tls_m->al(1, 4); return p;'])
print('\n'.join(t[:2]+y))
x=g('00fd1408'); x=x.replace("'._Z1fRK2MsfR2Tf'","'._Z1fjfj'").replace('void f(const Ms& mm, float t, Tf& oo)','void f(u32 mm, float t, u32 oo)')
x=opt(x,'pp',['const Ms* M = (const Ms*)mm; Tf* o = (Tf*)oo;'])
x=x.replace('e = e * (e * (d * -0.5f) + 1.5f);','@{ee}')
x=x.replace('@{if}','@{iif}'); x=re.sub(r"\*\*\{'if':\[.*?\]\}",'iif=[]',x); x=opt(x,'iif',['q.q = h; if (u < 0.5f) q.q = lp(M->m_32.q, q.q, u + u); else q.q = lp(q.q, M->m_48.q, u + u - 1.0f);','q.q = h; if (u < 0.5f) q.q = lp(M->m_32.q, h, u + u); else q.q = lp(h, M->m_48.q, u + u - 1.0f);'])
print(x[:-1]+",ee=['e = e * (e * (e * (d * -0.5f)) + 1.5f);','e = e * (e * e * (d * -0.5f) + 1.5f);','e = e * (1.5f - 0.5f * d * e * e);'])")
