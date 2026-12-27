from gg import *
s=open(S+'/m293.body').read()
IG=['Ls8* l = m_220; if (!l) { Ls8* n = new Ls8; m_220 = n; l = n; } return l;','Ls8* r; if (m_220) r = m_220; else { Ls8* n = new Ls8; m_220 = n; r = n; } return r;','if (!m_220) { Ls8* n = new Ls8; m_220 = n; } return m_220;','Ls8* r = m_220; if (r) return r; r = new Ls8; m_220 = r; return r;']
AL=['return tls_m->al(1, 4);','void* r; FL* q = &tls_m->f[1]; ND* p = q->h; if (p) { q->n--; q->h = p->nx; r = p; } else r = tls_m->sl(1, 4); return r;']
i=s.index("_df="); t=s[i:].split('\n')[:2]
i=s.index("for _a,_c in (('00f2b518'"); y=s[i:].split('\n')[:2]
y[1]=y[1].rstrip(); y[1]=opt(y[1],'ig',IG); y[1]=y[1].replace(".replace(\"return tls_m->al(1, 4);\",\"@{al}\")",'')
print('\n'.join(t+y))
x=g('00df3ff4'); x=opt(x,'ig',IG); x=opt(x,'ct',['A0() : d(0), n(0), c(0x8000) {}','A0() { c = 0x8000; d = 0; n = 0; }']); x=x.replace("_en.replace(","_en.replace('return tls_m->al(1, 4);','@{al}').replace(",1)
print(x[:-1]+",al=%r)"%AL)
