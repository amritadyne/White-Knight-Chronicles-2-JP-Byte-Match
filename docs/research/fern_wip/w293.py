from gg import *
s=open(S+'/m292.body').read()
i=s.index("_df="); t=s[i:].split('\n')[:2]
i=s.index("for _a,_c in (('00f2b518'"); y=s[i:].split('\n')[:2]
y[1]=y[1].rstrip().replace('m_52;','M52;').replace('m_52','A').replace('M52;','m_52;').replace('X::~X() {','X::~X() { @{ar}')[:-1]+",ar=['hkArray<EN*>& A = m_52;','const hkArray<EN*>& A = m_52;'],ig=['if (!m_220) m_220 = new Ls8; return m_220;','Ls8* l = m_220; if (!l) { l = new Ls8; m_220 = l; } return l;'])"
y[1]=y[1].replace('_en.replace(','_en.replace("if (!m_220) m_220 = new Ls8; return m_220;","@{ig}").replace(')
y[1]=y[1].replace('for (int i = 0; i < A.@{n}; i++) { @{lp} }','@{lo}')
y[1]=opt(y[1],'al',['return tls_m->al(1, 4);']); y[1]=re.sub(r",lp=\[.*?\](?=,ar=)","",y[1])
LP='if (A[i]->lb().ix(static_cast<EL*>(this)) >= 0) A[i]->rm(this);'
y[1]=y[1][:-1]+",lo=%r)"%['for (int i = 0; i < A.m_size; i++) { '+LP+' }','int i = 0; while (i < A.m_size) { '+LP+' i++; }','for (int i = 0; i < A.m_size; i++) { EN* e = A[i]; if (e->lb().ix(static_cast<EL*>(this)) >= 0) A[i]->rm(this); }']
print('\n'.join(t+y))
print("""F('00df3ff4','._ZN2EN2rmEPv',_en.replace("rm(EL* p) __asm__(\\"fn_00df3ff4\\")","rm(void* p)").replace("struct EN {","struct EL; struct EN {").replace("if (!m_220) m_220 = new Ls8; return m_220;","@{ig}").replace('A0() : d(0), n(0), c(0x8000) {}','@{ct}').replace('return i; return -1; } };','return i; return -1; } int iy(void* p) const { void** e = d; const int m = n; for (int i = 0; i < m; i++) if (e[i] == p) return i; return -1; } };')+'\\nvoid EN::rm(void* p) { @{b} }',gb=[''],ct=['A0() : d(0), n(0), c(0x8000) {}','A0() { c = 0x8000; d = 0; n = 0; }','A0() { d = 0; n = 0; c = 0x8000; }','A0() { n = 0; d = 0; c = 0x8000; }'],ig=['if (!m_220) m_220 = new Ls8; return m_220;','Ls8* l = m_220; if (!l) { l = new Ls8; m_220 = l; } return l;'],b=['A0& a = gt()->b; const int i = a.ix(p); a.d[i] = 0;','A0& a = gt()->b; a.d[a.ix(p)] = 0;','Ls8* l = gt(); A0& a = l->b; a.d[a.ix(p)] = 0;','A0& a = gt()->b; const int i = a.iy(p); a.d[i] = 0;'])""")
x=g('00fd1408').replace('lp(const V4& a, const V4& b, float t)','lp(@{ab}, float t)')
x=x.replace('V4 h = vec_madd(s, spl(e), z4()); @{iif}','@{iif}')
x=opt(x,'iif',['q.q = vec_madd(s, spl(e), z4()); if (u < 0.5f) q.q = lp(M->m_32.q, q.q, u + u); else q.q = lp(q.q, M->m_48.q, u + u - 1.0f);','const V4 h = vec_madd(s, spl(e), z4()); q.q = h; if (u < 0.5f) q.q = lp(M->m_32.q, h, u + u); else q.q = lp(h, M->m_48.q, u + u - 1.0f);'])
x=opt(x,'ee',['e = e * (e * (e * (d * -0.5f)) + 1.5f);','e = e * (1.5f + e * (e * (d * -0.5f)));'])
print(x[:-1]+",ab=['V4 a, V4 b','const V4& a, const V4& b'])")
