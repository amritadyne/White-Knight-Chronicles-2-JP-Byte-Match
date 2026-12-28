import os,re,sys; S=os.environ['S']; exec(open(S+'/n232.py').read().split('W=[]\n')[0])
v=v.replace('p->m_c = c | p->m_c;','p->m_c = (int)p->m_c | c;')
E='if (l == 0) Li_X::add(p, new Cc_X(i), g_0157f46c); else Li_X::add(p, (Fc_X*)&uf_X<Cc_X>(*l, g_0157f46c, g_0157f468), g_0157f46c);'; assert E in v
N='''static inline const Cc_X& ue_X(const Lc_X& c) {
  Lk_X l(0); const Fc_X* ps = g_0157f468; sz i = g_0157f46c; const @T* pf = (const @T*)fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = (const @T*)ps; else if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else { pf = (const @T*)ps; g_0157f468 = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }
  return *(const Cc_X*)pf;
}
'''
U='uf_X<Cc_X>(*l, g_0157f46c, g_0157f468)'
W=[]
k='extern "C" const Pu_X& fn_00bce350'
for t in ('Fc_X','Cc_X','Vb_X'):
  W.append(v.replace(k,N.replace('@T',t)+k).replace(U,'ue_X(*l)'))
  W.append(v.replace(k,N.replace('@T',t).replace('const Cc_X& ue','const Cc_X* ue').replace('return *(const Cc_X*)pf','return (const Cc_X*)pf')+k).replace('&'+U,'ue_X(*l)'))
W.append(v.replace(E,'{ const Fc_X* f; if (l == 0) f = new Cc_X(i); else f = &%s; Li_X::add(p, (Fc_X*)f, g_0157f46c); }'%U))
W.append(v.replace(E,'if (l == 0) Li_X::add(p, new Cc_X(i), g_0157f46c); else { const Cc_X& f = %s; Li_X::add(p, (Fc_X*)&f, g_0157f46c); }'%U))
W.append(v.replace(E,'if (l == 0) Li_X::add(p, new Cc_X, g_0157f46c); else Li_X::add(p, (Fc_X*)&%s, g_0157f46c);'%U))
W.append(v.replace(E,'Li_X::add(p, l == 0 ? new Cc_X(i) : (Fc_X*)&%s, g_0157f46c);'%U))
v2=v.replace('Cc_X(sz r = 0) : Vb_X(r) { Lf_X i("C"); init(i); }','Cc_X(sz r = 0) : Vb_X(r) { init(Lf_X("C")); }')
v3=v.replace('*p = new Cc_X;','*p = new Cc_X(Lf_X("C"));')
v4=v.replace('*p = new Cc_X;','{ Cc_X* q = new Cc_X; *p = q; }')
W+=[v2,v3,v4]
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
