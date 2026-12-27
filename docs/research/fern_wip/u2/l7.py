exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
O=[]
# 5b87c
OB='struct Ob { char z[296]; int m_296; int m_300, m_304; }; struct Ot { Pq a, b; int c, z[4]; int d; };\n'
for init in ('o->d = 0; o->a.a = 0; o->a.b = 0; o->b.a = 0; o->b.b = 0; o->c = 0; o->z[0] = 0; o->z[1] = 0; o->z[2] = 0; o->z[3] = 0;',):
 for ca in ('i.b = id.b; i.a = id.a;','i.a = id.a; i.b = id.b;'):
  for ty in ('s64','int'):
   for fin in ('o->a.b = id.b; o->a.a = id.a; o->b.b = y; o->b.a = x; o->c = (*pa)->m_296;','o->a.a = id.a; o->a.b = id.b; o->b.a = x; o->b.b = y; o->c = (*pa)->m_296;','o->a = *(Pq*)&i; o->b = *(Pq*)&j; o->c = (*pa)->m_296;'):
    O.append((W(OB).replace('g_015349d0_[]','g_015349d0_[]')+stub('int','stub_00a59fa8','void*, Ob*, Ob*'),K('%s Pp i, j; %s Ob* q = V.m_16(G.a, i); *pa = q; if (!q) return -16; int x = q->m_300, y = q->m_304; j.a = x; j.b = y; Ob* s = V.m_16(G.b, j); *pb = s; if (!s) return -11; %s o->d = stub_00a59fa8(k, *pa, s); return 0;'%(init,ca,fin))))
go('00a5b87c','Pq id, Ot* o, Ob** pa, Ob** pb, void* k','2PqP2OtPP2ObS4_Pv',O,'int',700)
# 5c228
h='''struct Ms { int a[5]; int b[4]; }; struct Ev { int m_0, m_4, m_8, m_12, m_16, m_20; int* m_24; void (*m_28)(); int m_32; int m_36[9]; struct Rq* m_72; }; struct R9 { int v[9]; };
struct Rq { int y[2]; int m_8; int m_12; int z[3]; R9 m_28; }; struct Sb { char z[52]; int m_52; char y[12]; int m_68; }; struct Vt { int z[3]; int (*m_12)(Sb*, Ev*); }; extern "C" { extern const Vt g_013544c4_; void fn_00a5c6e4(); }\n'''
P5=[]
for ms in ('struct Ms { int a[5]; int b[4]; };','struct Ms { int a, b, c, d, e, f, g, h, i; };'):
 for asg in ('e.m_0 = m.a; e.m_4 = m.b; e.m_8 = m.c; e.m_12 = m.d; e.m_16 = m.e; e.m_20 = m.f; e.m_32 = m.i;',):
  if '[5]' in ms: continue
  for c9 in ('*(R9*)e.m_36 = q->m_28;',):
   for tl in ('e.m_72 = q; e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4;','e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4; e.m_72 = q;'):
    for at in ('u32','int'):
     P5.append((h.replace('struct Ms { int a[5]; int b[4]; };',ms)+stub('Ms','stub_00a5e5c4','int, int, int, int, u32, %s'%at),'int r = -26; if (q->m_8 == 0) { Ev e; Ms m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12); %s %s %s r = g_013544c4_.m_12(s, &e); q->m_52 = s->m_68; q->m_8 = s->m_68; } return r;'.replace('q->m_52','((int*)q)[13]')%(asg,c9,tl)))
go('00a5c228','Rq* q, Sb* s, int a, int b','P2RqP2Sbii',P5,'int',900)
# 5c778
h='struct Ev { int m_0, m_4; const char* m_8; }; struct Sl { int z[6]; void (*m_24)(int, Ev*, void*); struct { char b[28]; } m_28; int m_56, m_60; char y[32]; }; struct Vu { int z[8]; void (*m_32)(Sl*); }; extern "C" { extern const Vu g_0135441c_; }\n'+X('void','00bc80a0','void*, int, int').replace('fn_','fn_')
O=[]
for hh2 in (h.replace('(*m_32)(Sl*)','(*m_32)(Sl*, Ev*)'),):
 for b in ('if (!p) return; Ev e; e.m_0 = 200; e.m_4 = 0; e.m_8 = "Subscription Aborted"; for (u32 i = 0; i != 32; i++) { Sl* s = &p[i]; g_0135441c_.m_32(s, &e); if (s->m_24) { s->m_56 = -937; s->m_60 = 1; s->m_24(0, &e, &s->m_28); } memset(s, 0, 96); }','if (p) { Ev e; e.m_0 = 200; e.m_4 = 0; e.m_8 = "Subscription Aborted"; for (int i = 0; i < 32; i++) { Sl* s = &p[i]; g_0135441c_.m_32(s, &e); if (s->m_24) { s->m_56 = -937; s->m_60 = 1; s->m_24(0, &e, &s->m_28); } memset(s, 0, 96); } }','if (p) { Ev e = {200, 0, "Subscription Aborted"}; u64 i = 0; do { Sl* s = &p[i++]; g_0135441c_.m_32(s, &e); if (s->m_24) { s->m_56 = -937; s->m_60 = 1; s->m_24(0, &e, &s->m_28); } memset(s, 0, 96); } while (i != 32); }'):
  O.append((hh2.split('extern "C" void fn_00bc80a0')[0]+'extern "C" void* memset(void*, int, unsigned int);\n',b))
go('00a5c778','Sl* p','P2Sl',O,'void',900)
