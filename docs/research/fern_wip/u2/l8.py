zz=open(__import__('os').environ['S']+'/u2/l7.py').read()
exec(zz.split("# 5c228")[0].split("\nfor init in")[0].replace("O=[]\n# 5b87c",""))
O=[]
DD='struct Ot { int a0, a1, b0, b1; int c, z[4]; int d; }; struct Ob { char z[296]; int m_296; int m_300, m_304; };\n'
Z=['o->d = 0; o->a0 = 0; o->a1 = 0; o->b0 = 0; o->b1 = 0; o->c = 0; o->z[0] = 0; o->z[1] = 0; o->z[2] = 0; o->z[3] = 0;','o->d = o->z[3] = o->z[2] = o->z[1] = o->z[0] = o->c = o->b1 = o->b0 = o->a1 = o->a0 = 0;']
for z in Z:
 for dcl in ('Pp i, j;','Pp j, i;'):
  for u in ('int ib = id.b, ia = id.a; i.b = ib; i.a = ia; Ob* q = V.m_16(G.a, i); *pa = q; if (!q) return -16; int x = q->m_300, y = q->m_304; j.a = x; j.b = y; Ob* s = V.m_16(G.b, j); *pb = s; if (!s) return -11; Ob* t = *pa; o->a1 = ib; o->a0 = ia; o->b1 = y; o->c = t->m_296; o->b0 = x; o->d = stub_00a59fa8(k, t, s); return 0;',
   'i.a = id.a; i.b = id.b; Ob* q = V.m_16(G.a, i); *pa = q; if (!q) return -16; int x = q->m_300, y = q->m_304; j.a = x; j.b = y; Ob* s = V.m_16(G.b, j); *pb = s; if (!s) return -11; Ob* t = *pa; o->a0 = id.a; o->a1 = id.b; o->b0 = x; o->b1 = y; o->c = t->m_296; o->d = stub_00a59fa8(k, t, s); return 0;'):
   O.append((W(DD).replace('struct Ob; ','struct Ob; ')+stub('int','stub_00a59fa8','void*, Ob*, Ob*'),K('%s %s %s'%(z,dcl,u))))
go('00a5b87c','Pq id, Ot* o, Ob** pa, Ob** pb, void* k','2PqP2OtPP2ObS4_Pv',O,'int',1300)
h='struct Ev { int m_0, m_4; const char* m_8; }; struct Sl { int z[6]; void (*m_24)(int, Ev*, void*); struct { char b[28]; } m_28; int m_56, m_60; char y[32]; }; struct Vu { int z[8]; void (*m_32)(Sl*, Ev*); }; extern "C" { extern const Vu g_0135441c_; void* memset(void*, int, unsigned int); }\n'
O=[]
for it in ('u64','s64'):
 for l in ('IT i = 0; do { Sl* s = (Sl*)((char*)p + (u32)i * 96); i++; B } while (i != 32);','for (IT i = 0; i != 32; i++) { Sl* s = (Sl*)((char*)p + (u32)i * 96); B }','for (IT i = 0; i < 32; i++) { Sl* s = &p[i]; B }','for (IT i = 0; i < 32; i++) { Sl* s = p + (u32)i; B }','for (IT i = 0; i < 32; i++) { Sl* s = (Sl*)((u32)p + i * sizeof(Sl)); B }'):
  for iv in ('Ev e; e.m_0 = 200; e.m_4 = 0; e.m_8 = "Subscription Aborted";',):
   O.append((h,('if (p) { %s %s }'%(iv,l)).replace('IT',it).replace('B','g_0135441c_.m_32(s, &e); if (s->m_24) { s->m_56 = -937; s->m_60 = 1; s->m_24(0, &e, &s->m_28); } memset(s, 0, 96);')))
O=[(h,b.replace('"Suemset','"Su').replace('g_0135441c_.m_32(s, &e); if (s->m_24) { s->m_56 = -937; s->m_60 = 1; s->m_24(0, &e, &s->m_28); } memset(s, 0, 96); }','XX',0)) for h,b in O]
O=[(h,b) for h,b in O]
go('00a5c778','Sl* p','P2Sl',O,'void',900)
exec(zz.split("# 5c228\n")[1].split("# 5c778")[0].replace('struct Ev {','struct Rq; struct Ev {').replace("go('00a5c228'","P5=[(h.replace('[S','[S'),b) for h,b in P5]\ngo('00a5c228'"))
import bat
