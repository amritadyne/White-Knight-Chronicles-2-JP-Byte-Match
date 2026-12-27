zz=open(__import__('os').environ['S']+'/u2/n4.py').read()
exec(zz[:zz.index("s=zz[zz.index")].replace('n3.py','n3.py')); z4=zz; zz=open(__import__('os').environ['S']+'/u2/n3.py').read()
s=zz[zz.index("\nO=[]\nh='struct Sx;"):].replace("'void',900","'void',4500").replace('memset(&v, 0, 20);','').replace('E2 v;','E2 v = {0};').replace("O.append((h.replace('ZZ',z),'en(s); %s'","0 and O.append((h.replace('ZZ',z),'en(s); %s'"); s=s.replace('struct E2 { Sx* s; int m_4','struct E2 { union { Sx* s; int q; }; int m_4') if 0 else s; exec(s)
O=[]
s=z4[z4.index("\nh='struct Cx; struct Q3"):z4.index("\nO=[]\nfor z in ('o->c = 0; o->a")]; exec(s)
z='o->c = 0; o->a = 0; o->b = 0;'
hh_=h.replace('(*m_88)(int','(*m_88)(u32')
T='if (c->m_1092 == 2) { int t = r; g_01531664_->m_88(c->m_1100, &t); o->c = o->b + t; } else o->c = o->b + c->m_1080;'
Tt='r = stub_00a2e4f8(&o->a, c); if (r == 0) { u32 e = stub_00a2e57c(&o->b, c); if (e) return e; %s } return r;'%T
for b in ('u32 r = 3; if (!o) goto out; %s if (!c) goto out; r = stub_00a2e4f8(&o->a, c); if (r) goto out; { u32 e = stub_00a2e57c(&o->b, c); if (e) return e; %s } out: return r;'%(z,T),
 'u32 r = 3; if (o == 0) return 3; %s if (c == 0) return 3; %s'%(z,Tt),'u32 r = 3; if (o != 0) { %s if (c) { r = stub_00a2e4f8(&o->a, c); if (r) return r; u32 e = stub_00a2e57c(&o->b, c); if (e) r = e; else { %s } } } return r;'%(z,T),'u32 r; if (!o) r = 3; else { %s if (!c) r = 3; else { r = stub_00a2e4f8(&o->a, c); if (r == 0) { u32 e = stub_00a2e57c(&o->b, c); if (e) return e; %s } } } return r;'%(z,T),'u32 r = 3; if (o) { %s } if (o && c) { r = stub_00a2e4f8(&o->a, c); if (r == 0) { u32 e = stub_00a2e57c(&o->b, c); if (e) return e; %s } } return r;'%(z,T)):
 for rt_ in ('u32',):
  O.append((hh_,b)); O.append((hh_.replace('static u32 __attribute__((noinline)) stub_00a2e4f8','static u32 __attribute__((noinline)) stub_00a2e4f8'),b.replace('int t = r;','int t = 0;')))
go('00a3103c','Q3* o, Cx* c','P2Q3P2Cx',O,'u32',900)
s=open(__import__('os').environ['S']+'/u2/n2.py').read(); s=s[s.index("\nO=[]\nh0="):s.index("\ngo('00a2ffc4'")].replace("+'struct Nd","+'struct Gv; struct Nd"); exec(s); hh_=O[0][0]
K1='if (((Cx*)c)->m_1092 != 2) return; Gv* g = G; if (!g || !on || !g->m_284) return; g->m_220(c, id); '
BB='if (n && (n->m_16 == ((Cx*)c)->m_1028 || n->m_12 == ((Cx*)c)->m_1028)) n->m_68[id] = 0;'
O2=[]
for ii in ('int','u32'):
 for l in ('II i = 0; while (i < G->m_248) { Nd* n = G->m_36(i); BB i++; }','II i = 0; while (i < G->m_248) { Nd* n = G->m_36(i); BB i = i + 1; }','II i = 0; if (G->m_248) do { Nd* n = G->m_36(i); BB i++; } while (i < G->m_248);','II i = 0; while (i < G->m_248) { int k = i; Nd* n = G->m_36(k); BB i++; }','for (II i = 0; i < G->m_248; i++) { Gv* h = G; Nd* n = h->m_36(i); BB }','for (II i = 0; i < G->m_248; i++) { Nd* n = (G->m_36)((int)i); if (!n) continue; if (n->m_16 != ((Cx*)c)->m_1028) { if (n->m_12 != ((Cx*)c)->m_1028) continue; } n->m_68[id] = 0; }'):
  O2.append((hh_,(K1+l).replace('BB',BB).replace('II',ii).replace('i < G','(u32)i < G').replace('G->','g_01531660_->').replace('= G;','= g_01531660_;')))
go('00a2ffc4','u16 id, int on, u32 c','tij',O2,'void',900)
