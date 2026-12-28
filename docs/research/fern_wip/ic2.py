from hv1 import *; from cds import *
x=open(S+'/hp/ic1.cpp').read()
c1='return &((const So*)s)->m_80;'; c0='return &((const So*)s)->m_32;'; c12='return fq(((const So*)s)->m_24);'; c13='return fq(fch(s));'
D='const Sq* fch(const Sq* s) __asm__("fn_00e655dc");'; x=x.replace(D,'',1); T=D+'\nstruct Sm : Sq { int q[4]; hkV m_32; }; struct Sn : Sq { int q[4]; hkV w[3]; hkV m_80; }; struct Sk : Sq { int q[4]; const Sq* m_24; const Sq* ch() const { return m_24; } }; struct Sj : Sq { const Sq* ch() const { return fch(this); } };\n'
i=x.index('extern const hkV&') if 'extern const hkV&' in x else x.index('extern const hkV g_z'); x=x[:i]+T+x[i:]
def V(a,b,ty,m): return [a,'return &((const %s*)s)->%s;'%(ty,m),'{ const %s* t = (const %s*)s; return &t->%s; }'%(ty,ty,m),'{ const %s* const t = static_cast<const %s*>(s); const hkV& v = t->%s; return &v; }'%(ty,ty,m)]
s12=['return fq(((const Sk*)s)->m_24);','{ const Sk* t = (const Sk*)s; return fq(t->m_24); }','{ const Sk* t = (const Sk*)s; return fq(t->ch()); }','{ const Sk* t = (const Sk*)s; const Sq* c = t->ch(); return fq(c); }','{ s = ((const Sk*)s)->m_24; return fq(s); }']
s13=['{ const Sq* c = fch(s); return fq(c); }','{ const Sj* t = (const Sj*)s; return fq(t->ch()); }','{ const Sj* t = (const Sj*)s; return fq(fch(t)); }','{ const Sj* t = (const Sj*)s; const Sq* c = fch(t); return fq(c); }','{ const Sj* t = (const Sj*)s; const Sq* c = t->ch(); return fq(c); }']
s=cds('00df1bf0',x,[('80',c1,V(c1,0,'Sn','m_80')),('32',c0,V(c0,0,'Sm','m_32')),('12',c12,s12),('13',c13,s13),('sw','switch (s->ty())',['switch ((u32)s->ty())','const int k = s->ty(); switch (k)']),('sg','virtual int ty() const',['virtual u32 ty() const']),('rt','fch(const Sq* s) __asm__',['fch(const void* s) __asm__'])],secs=90); show(s)
