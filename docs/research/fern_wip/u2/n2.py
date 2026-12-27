import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
LE='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | (x >> 24) | ((x >> 8) & 0xff00); }\n'
H='struct Wv { char z[8]; u32 m_8; u32 m_12; };\n'+LE+stub('Wv*','stub_00a9360c','void*')
E('00a93794','void* p','Pv',['Wv* w = stub_00a9360c(p); int r; if (w != 0) r = le(w->m_8); else r = -1; return r;','Wv* w = stub_00a9360c(p); return w ? (int)le(w->m_8) : -1;'],'int')
E('00a937e4','void* p','Pv',['Wv* w = stub_00a9360c(p); int r; if (w != 0) r = le(w->m_12) & 0x7fffffff; else r = -1; return r;','Wv* w = stub_00a9360c(p); return w ? (int)(le(w->m_12) & 0x7fffffff) : -1;'],'int')
H=LE+'struct Tb { u32 a[2]; u32 v[1]; }; struct T2 { u32 a[2]; u32 v[1][2]; }; struct T5 { u32 a[4]; u32 v[1][3]; }; struct Rs { u32 z0[5]; char* m_20; u32 z24; T2* m_28; int m_32; Tb* m_36; T2* m_40; T2* m_44; int m_48; Tb* m_52; int m_56; T2* m_60; int m_64; u32 z68[3]; Tb* m_80; int m_84; u32 z88[2]; T5* m_96; int m_100; T5* m_104; int m_108; u32 z112[29]; int m_x; u32 q[50]; };\n'+stub('Rs*','stub_00a93b0c','int, const char*')
E('00a950f4','int id, int k','ii',['Rs* r = stub_00a93b0c(id, "FindAdsr"); if (r && r->m_80 && k >= 0 && k <= r->m_84 - 1) return (void*)le(r->m_80->v[k]); return 0;','Rs* r = stub_00a93b0c(id, "FindAdsr"); u32 o = 0; if (r && r->m_80 && k >= 0 && k <= r->m_84 - 1) o = le(r->m_80->v[k]); return (void*)o;','Rs* r = stub_00a93b0c(id, "FindAdsr"); u32 o; if (r && r->m_80 && k >= 0 && k <= r->m_84 - 1) o = le(r->m_80->v[k]); else o = 0; return (void*)o;'],'void*')
E('00a942e4','int id, int k','ii',['Rs* r = stub_00a93b0c(id, "GetWaveSurroundCount"); if (r && r->m_44 && k >= 0 && k <= r->m_48 - 1) return le(r->m_44->v[k][0]); return 0;','Rs* r = stub_00a93b0c(id, "GetWaveSurroundCount"); u32 o; if (r && r->m_44 && k >= 0 && k <= r->m_48 - 1) o = le(r->m_44->v[k][0]); else o = 0; return o;'],'int')
for a,n,m,c in (('00a93fa0','GetWaveSurroundTop','m_44','m_48'),('00a93cac','GetWaveMarkerTop','m_40','m_48')):
    E(a,'int id, int k, int* n','iiPi',['Rs* r = stub_00a93b0c(id, "%s"); if (r && r->M && k >= 0 && k <= r->C - 1) { *n = le(r->M->v[k][0]); return r->m_20 + le(r->M->v[k][1]); } return 0;'.replace('M',m).replace('C)','x').replace('r->C',"r->"+c)%n,'Rs* r = stub_00a93b0c(id, "%s"); if (!r) return 0; if (!r->M || k < 0 || k > r->C - 1) return 0; *n = le(r->M->v[k][0]); return r->m_20 + le(r->M->v[k][1]);'.replace('M',m).replace('r->C','r->'+c)%n],'char*')
for a,n,m,c in (('00a96f20','FindConf','m_104','m_108'),('00a96fd8','FindBusParam','m_96','m_100')):
    H2=H; H+='extern u8 g_012043a0_[];\n'
    E(a,'int id, int k','ii',['Rs* r = stub_00a93b0c(id, "%s"); if (!r) return 0; if (!r->M || k < 0 || k > r->C - 1) return 0; if (r->M->v[k][0] == 0) return (char*)g_012043a0_; return r->m_20 + le(r->M->v[k][0]);'.replace('M',m).replace('r->C','r->'+c)%n,'Rs* r = stub_00a93b0c(id, "%s"); if (r && r->M && k >= 0 && k <= r->C - 1) { if (r->M->v[k][0]) return r->m_20 + le(r->M->v[k][0]); return ""; } return 0;'.replace('M',m).replace('r->C','r->'+c)%n],'const char*')
    H=H2
E('00a952ac','int id, int k, int* n','iiPi',['Rs* r = stub_00a93b0c(id, "FindRgn"); if (r && r->m_28 && k >= 0 && k <= r->m_32 - 1) { *n = le(r->m_28->v[k][0]); if (*n > 0) return r->m_20 + le(r->m_28->v[k][1]); } return 0;'],'char*')
