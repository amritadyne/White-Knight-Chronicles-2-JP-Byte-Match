import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
H='struct Sl { int m_0; char m_4[8]; char m_12[16]; char m_28[572]; }; struct Gs { u32 a[2]; Sl m_8[16]; }; extern Gs g_0153abe0_; extern "C" int fn_00bc97a0(const char*, const char*);\n'+'extern "C" int fn_00ab51a4(const char*, const char*);\n'
for D in ('',): 
  H0=H
  for H in (H0,H0.replace('extern Gs g_0153abe0_;','Gs g_0153abe0_;')):
    for a,m,c in (('00aab868','m_28','fn_00ab51a4(n, s->m_28)'),('00aab930','m_12','fn_00bc97a0(s->m_12, n) == 0')):
        O=[]
        for l in ('Sl* s = g_0153abe0_.m_8; for (int i = 0; i < 16; i++, s++) { if (s->m_0 < 0) continue; if (s->M[0] == 0) continue; if (C) return i; } return -1;','Sl* s = g_0153abe0_.m_8; for (int i = 0; i < 16; i++, s++) { if (s->m_0 >= 0 && s->M[0] && C) return i; } return -1;','for (int i = 0; i < 16; i++) { Sl* s = &g_0153abe0_.m_8[i]; if (s->m_0 < 0) continue; const char* q = s->M; if (*q == 0) continue; if (C) return i; } return -1;','for (int i = 0; i < 16; i++) { Sl* s = &g_0153abe0_.m_8[i]; if (s->m_0 >= 0) { if (s->M[0]) { if (C) return i; } } } return -1;','int i; for (i = 0; i < 16; i++) { if (g_0153abe0_.m_8[i].m_0 >= 0 && g_0153abe0_.m_8[i].M[0] && C) return i; } return -1;'.replace('C)',c.replace('s->','g_0153abe0_.m_8[i].')+')')): O.append(l.replace('C)',c+')').replace('M',m))
        E(a,'const char* n','PKc',O,'int')
