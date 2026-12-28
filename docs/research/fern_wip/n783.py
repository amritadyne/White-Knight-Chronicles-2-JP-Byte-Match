import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n781 import *; import n776
B=AI(ch('a','1','0','D',372)); H=n776.H
E='extern const Pf_0103d110& uf_0103d110(const Lo& l)'; U='const Pf_0103d110& pf = uf_0103d110(lo);'; G='const Bs<char> g = pf.gr();'
X={'fb':H((E,E.replace('Pf_0103d110&','Fb&')),(U,'const Pf_0103d110& pf = (const Pf_0103d110&)uf_0103d110(lo);')),
'u':H((E,E.replace('const Pf_0103d110&','u32')),(U,'const Pf_0103d110& pf = *(const Pf_0103d110*)uf_0103d110(lo);')),
's':H((E,E.replace('const Pf_0103d110&','int')),(U,'const Pf_0103d110& pf = *(const Pf_0103d110*)uf_0103d110(lo);')),
'g1':H((U,'const Pf_0103d110* pp = &uf_0103d110(lo); const Pf_0103d110& pf = *pp;'),(G,'const Bs<char> g = pp->gr();')),
'fg':H((E,E.replace('Pf_0103d110&','Fb&')),(U,'const Fb& fb = uf_0103d110(lo); const Pf_0103d110& pf = (const Pf_0103d110&)fb;'),(G,'const Bs<char> g = ((const Pf_0103d110&)fb).gr();')),
'nc':H(('struct Ng_0103d110 {','struct Pn : Pf_0103d110 { Bs<char> grx() const { return gr(); } };\nstruct Ng_0103d110 {'),(G,'const Bs<char> g = ((const Pn&)pf).grx();')),
'gi':H(('struct Ng_0103d110 {','static inline Bs<char> grx(const Pf_0103d110& p) { return p.gr(); }\nstruct Ng_0103d110 {'),(G,'const Bs<char> g = grx(pf);')),
'cc':H((U,'Pf_0103d110& pf = (Pf_0103d110&)uf_0103d110(lo);')),
'vp':H((U,'const Pf_0103d110* const volatile& q = 0; const Pf_0103d110& pf = uf_0103d110(lo);')),
'ft':H(('  const Pf_0103d110& pf','  typedef Bs<char> (*Fg)(const Pf_0103d110*);\n  const Pf_0103d110& pf')),
}
J=[(X[k](B),k) for k in X]; r=run(A,SY,J,['-O2']); print([x[:2] for x in r])
