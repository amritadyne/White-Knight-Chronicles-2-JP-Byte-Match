import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/k6.py').read()
T6=t; exec(t[:t.index("H='extern int g_0141c3d0_[]")]); t=T6
if 'exc' in os.environ['FL']:
    exec(t[t.index("H='''typedef long long s64; struct Cc"):t.index("E('00ab6f58'")])
    H=H.replace('int m_16, m_20, m_24;','u32 m_16, m_20, m_24;')
    E('00ab6f58','Cc* c, Rg* r, int i, Ot* o','P2CcP2RgiP2Ot',[x+' return o;' for x in O],'Ot*')
    k=open(S+'/u2/k7.py').read()
    exec(t[t.index("H='''typedef long long s64; struct Bk"):t.index("O=[]\nfor c1")])
    exec(k[k.index("H=H.replace('s64 m_40, m_48; }'"):k.index("O=[]\nfor l in ('for (int i")])
    l='for (int i = 0; i < c->m_224; i++) { Bk* e = &c->m_228[i];'; q='if (e->m_0 == 2) continue; if (k->m_8 != e->m_24) continue; if (LK(k->m_0 != 0)) { if (!eq(e->m_40, h)) continue; } else if (e->m_40[0] != 0) continue;'
    r=' if (k->m_0) _Z10f_00acefb0PyPKc(h, k->m_0); '+l+q+' if (e->m_0 == 3) return -2; e->m_0 = _Z10f_00ade780v(); return i; } return -1;'
    E('00ab72c0','Cd* c, Ky* k','P2CdP2Ky',['s64 h[2]; '+z+r for z in ('h[0] = h[1] = 0;','h[1] = h[0] = 0;','h[0] = 0; h[1] = 0;','h[1] = 0; h[0] = 0;')],'int')
else:
    m=open(S+'/u2/m1.py').read()
    h1=open(S+'/u2/h1.py').read(); exec(h1[:h1.index("H=SN+'extern")])
    H='struct Gl { char z[44]; int m_44; }; extern Gl g_01538b14_;\n'+stub('int','stub_00a9f28c','')
    E('00a9f3e0','int x','i',['int q = -4096; if (x > -4097) { q = x; if (x > 4096) q = 4096; } '+z for z in ('if (g_01538b14_.m_44 != q) { g_01538b14_.m_44 = q; return stub_00a9f28c(); } return 0;','if (g_01538b14_.m_44 == q) return 0; g_01538b14_.m_44 = q; return stub_00a9f28c();')],'int')
    x=m[m.index("H='struct Rg { int a, b;"):]
    x=x.replace('struct { int m_0, m_4; } m_308[32];','int m_308[32][2];').replace('.m_308[c].m_0','.m_308[c][0]').replace('.m_308[c].m_4','.m_308[c][1]')
    exec(x)
    HS=SN+'extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); int fn_00a9c3ac(int); }\n'
    exec(m[m.index("H=HS.replace('char z42[6]; float'"):m.index("for a,n,d,o in")])
    E('00a9f4dc','int id','i',['float r = 0.0f; Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (s) r = __builtin_sqrtf(s->m_560); return r;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (s == 0) return 0; return __builtin_sqrtf(s->m_560);','Sn* s; if ((s = fn_00a9c84c(id, "GetPlayRms")) != 0) return __builtin_sqrtf(s->m_560); return 0.0f;','Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (!s) return 0.0; return __builtin_sqrt(s->m_560);','Sn* s = fn_00a9c84c(id, "GetPlayRms"); if (!s) return 0.0f; float q = s->m_560; return __builtin_sqrtf(q);'],'float')
    H0=H.replace('fn_00a9c84c(int, const char*)','fn_00a9c84c(int, const char*) __attribute__((pure))'); 
    H=H.replace('float fn_00a78b30(float)','int fn_00a78b30(float)')
