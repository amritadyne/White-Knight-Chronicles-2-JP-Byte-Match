exec(open(__import__('os').environ['S']+'/u2/yp4.py').read().split("print(len(W))")[0])
W=[]
U4='union Fl { u32 w; struct { u8 z0, z1, a, b; }; };'
def mk2(ret,al,b2,g='u16 g_0141c66a_[]',k='15',f=None):
    p=pre.replace('u16 g_0141c66a_[]',g)
    return p+'static inline %s at(Ts* p, u16* w) { %s }\n'%(ret[0],b2.replace('AL',al)+' return %s;'%ret[1])+'@@'
RT=[('char*','(char*)p + p->e[i].b'),('char*','(char*)((u32)p + p->e[i].b)'),('int','p->e[i].b'),('u32','p->e[i].b'),('u16','p->e[i].b'),('char*','(char*)p + o')]
A2=['int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; p->e[q] = g; *w = q; ','int q = p->m_132++; p->e[q].a = K; p->e[q].b = g_0141c66a_[K]; *w = q; ','int q = p->m_132++; Rg g = { K, h_()[K] }; p->e[q] = g; *w = q; ','int q = p->m_132++; Rg g; g.a = K; g.b = g_0141c66a_[K]; p->e[q] = g; *w = q; ']
A2=[A2[0],A2[1],A2[3]]
B2=['u16 k = *w; u32 i = k; if (k > 15) { AL i = (u16)q; }','u16 k = *w; int i = k; if (k > 15) { AL i = (u16)q; }','u16 k = *w; u32 i = k; if (k > 15) { AL i = *w; }']
V=[]
for r in RT:
 for a in A2:
  for b in B2:
   if ' o' in r[1]: b+=' int o = p->e[i].b;'
   hh=mk2(r,a,b)
   E='at(p, &p->m_%s)'
   if r[0]!='char*': E='((char*)p + at(p, &p->m_%s))'
   W.append(hh.replace('K','15').replace('@@',U4+'\nstatic inline u8 fl(int m) { %s }\nvoid f(Ts* p, int s, int d) { Fl r; r.b = fl(d); r.a = fl(s); *(u16*)%s = r.w; }\n// as ._Z1fP2Tsii 00b0055c\n'%(F,E%122)))
   for T,bd in (('union Fl { u32 w; struct { u32 z : 28, a : 1, b : 1, c : 1, d : 1; }; };','Fl r; r.d = a >> 24; r.c = a >> 16; r.b = a >> 8; r.a = a;'),('union Fl { u32 w; struct { u32 z : 28, a : 1, b : 1, c : 1, d : 1; }; };','Fl r; r.w = 0; r.d = a >> 24; r.c = a >> 16; r.b = a >> 8; r.a = a;'),('union Fl { u32 w; struct { u8 z0, z1, z2; u8 z : 4, a : 1, b : 1, c : 1, d : 1; }; };','Fl r; r.b = a >> 8; r.c = a >> 16; r.d = a >> 24; r.a = a;')):
    if a is A2[0]: V.append(hh.replace('K','5').replace('@@',T+'\nvoid f(Ts* p, u32 a) { %s *(u8*)%s = r.w; }\n// as ._Z1fP2Tsj 00afffd0\n'%(bd,E%102)))
run('00b0055c',W,900); run('00afffd0',V,900)
