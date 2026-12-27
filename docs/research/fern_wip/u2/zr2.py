import re,os,bat
S=os.environ['S']
for a in ('00a58134','00a582d4'):
    import glob
    s=open(S+'/keep/hj_%s.cpp'%a).read().replace('(u32)stub_00a43938(','stub_00a43938(').replace('static void* __attribute__((noinline)) stub_00a43938(char*, int) { void* r;','static int __attribute__((noinline)) stub_00a43938(char*, int) { int r;')
    i=s.index('if (stub_00a43938('); j=s.index('if (o->m_76') if a=='00a58134' else s.index('if (o->m_76')
    k=s.index('return g_0135441c_'); e=s.index(';',k)+1
    T=s[j:e]; U=[]
    m='o->m_144'
    C='if (stub_00a43938(o->m_44, 32) == 32) %s'
    U.append(C%'goto bad; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) goto bad; } else if (o->m_144.m_20 == 0) goto bad; } '+T+' bad: return -21;')
    U.append(C%'goto bad; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 != 9) { if (o->m_144.m_20 == 0) { bad: return -21; } } else if (o->m_144.m_4 == 0) return -21; } '+T)
    U.append('if (stub_00a43938(o->m_44, 32) != 32 && ck(&o->m_144)) { '+T+' } return -21;')
    U.append('if (!al(o)) return -21; '+T)
    U.append('if (!al2(o)) return -21; '+T)
    U.append(C%'return -21; switch (o->m_144.m_0) { case 0: break; case 9: if (o->m_144.m_4 == 0) return -21; break; default: if (o->m_144.m_20 == 0) return -21; } '+T)
    U.append('int r = al3(o); if (r) return r; '+T)
    U.append(C%'return -21; if (int r = al4(o)) return r; '+T)
    U.append(C%'return -21; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else { if (o->m_144.m_20 == 0) return -21; } } int r = -27; '+T.replace('return -27','return r').replace('return g_','r = g_')+' return r;')
    U.append('int r = -21; '+C%'return r; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return r; } else { if (o->m_144.m_20 == 0) return r; } } r = -27; '+T.replace('return -27','return r').replace('return g_','r = g_')+' return r;')
    ex='static inline int al(Ob* o) { if (stub_00a43938(o->m_44, 32) == 32) return 0; return ck(&o->m_144); }\nstatic inline bool al2(Ob* o) { return stub_00a43938(o->m_44, 32) != 32 && ck(&o->m_144); }\nstatic inline int al3(Ob* o) { if (stub_00a43938(o->m_44, 32) == 32) return -21; if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; } return 0; }\nstatic inline int al4(Ob* o) { if (o->m_144.m_0 != 0) { if (o->m_144.m_0 == 9) { if (o->m_144.m_4 == 0) return -21; } else if (o->m_144.m_20 == 0) return -21; } return 0; }\n'
    fi=re.search(r'(?m)^\w[^\n]* f\(',s).start()
    V=[]
    for u in U:
        for rt in ('int','s64'):
            V.append(s[:fi]+ex+s[fi:i].replace('int f(',rt+' f(')+u+s[e:])
    r,D=bat.score(a,V,fl=['-O2']); b=r.index(min(r)); print(a,r); bat.show(a,D[b],700)
    if min(r)==0: open(S+'/gm/u2_%s.cpp'%a,'w').write(V[b])
