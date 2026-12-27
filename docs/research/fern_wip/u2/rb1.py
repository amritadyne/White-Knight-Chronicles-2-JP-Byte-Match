exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Ky { u16 z[3]; u16 m_6; u32 y[3]; u32 m_20; }; struct Ot { float m_0; u32 m_4, m_8; void st(u32 a, u32 b, float w) { m_4 = a; m_8 = b; m_0 = w; } void s2(u32 a, u32 b, float w) { m_0 = w; m_4 = a; m_8 = b; } void s3(u32 a, u32 b, float w) { m_8 = b; m_0 = w; m_4 = a; } };\nstatic inline u32 ub(const u16* k, u32 n, u32 t) { u32 lo = 0, hi = n; while (lo < hi) { u32 m = (lo + hi) >> 1; if (k[m] <= t) lo = m + 1; else hi = m; } return lo; }\nstatic inline u32 uc(const u16* k, u32 n, u32 t) { u32 lo = 0, hi = n; while (lo < hi) { u32 m = (lo + hi) >> 1; if (k[m] > t) hi = m; else lo = m + 1; } return lo; }\n'
for t in ('u32 ti = (u32)t;','u64 ti = (u64)t;','int ti = (int)t;'):
 for st in ('st','s2','s3'):
  for ub in ('ub','uc'):
   for nt in ('u32','u16'):
    O.append((h,'if (t < 0.0f) t = 0.0f; %s %s n = k->m_6; const u16* p = (const u16*)(b + k->m_20); if (p[0] > ti || n <= 1) { o->%s(0, 0, 0.0f); return; } if (p[n - 1] <= ti) { o->%s(n - 1, n - 1, 0.0f); return; } u32 i = %s(p, n, ti); o->m_4 = i - 1; o->m_8 = i; o->m_0 = (t - (float)p[i - 1]) / (float)(p[i] - p[i - 1]);'%(t,nt,st,st,ub)))
A('00b26958','void*, const Ky* k, char* b, Ot* o, float t','PvPK2KyPcP2Otf',O,'void',900)
O=[]
h='extern "C" void* fn_00bc80a0(void*, int, u32); extern const char lbl_01333580[]; extern const char lbl_0000d510[];\nstruct Jb { u64 m_0; u16 m_8, m_10; u32 m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32, m_36; u64 m_40; u64 m_48, m_56, m_64, m_72, m_80; };\n'
SS=['p->m_0 = (u32)lbl_01333580;','p->m_8 = ((u32)lbl_0000d510 + 15) >> 4;','p->m_10 = 16;','p->m_12 = 0;','p->m_16 = 1;','p->m_20 = 128;','p->m_28 = 2816;','p->m_30 = 0;','p->m_36 = 0;','p->m_48 = (64ull << 32) | b;','p->m_56 = (15232ull << 32) | a;']
O.append((h,'fn_00bc80a0(p, 0, 256); '+' '.join(SS)))
O.append((h,'fn_00bc80a0(p, 0, 256); '+' '.join([SS[i] for i in (0,2,9,10,1,7,4,5,8,6,3)])))
O.append((h,'fn_00bc80a0(p, 0, 256); '+' '.join([SS[i] for i in (0,1,2,9,10,6,4,5,7,8,3)])))
A('00b3290c','Jb* p, u32 a, u32 b','P2Jbjj',O,'void',900)
O=[]
h='struct Cf { u32 m_0, m_4, z8[2], m_16, z20, m_24, m_28, m_32, m_36, m_40, z44, m_48, m_52; }; struct Oz { u32 m_0, m_4, m_8, m_12, m_16, m_20; };\nstatic inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }\n'
for o in itertools.permutations(('o->m_0 = al(c->m_48 * 256 * c->m_52 + c->m_0 * c->m_48 + (c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 896), 128) + 30976;','o->m_8 = al(c->m_16 * c->m_24 + c->m_40 * c->m_32, 1 << 20);','o->m_16 = al(al(c->m_40 * c->m_36, 128) + c->m_28, 128);')):
  for z in ('o->m_4 = 128; o->m_12 = 1 << 20; o->m_20 = 128; ',):
   O.append((h,z+' '.join(o))); O.append((h,' '.join(o)+' '+z)); O.append((h,o[0]+' o->m_4 = 128; '+o[1]+' o->m_12 = 1 << 20; '+o[2]+' o->m_20 = 128;'))
A('00b323c8','const Cf* c, Oz* o','PK2CfP2Oz',O,'void',900)
O=[]
h='struct Cu { u32 z[2]; u32* m_8; }; struct Cx { char z[592]; u32 a[16]; u32 c[16]; char y[11216]; u32 m_11936; };\nstatic inline void pu(Cu* k, u32 r, u32 v) { u32* p = k->m_8; k->m_8 = p + 2; p[0] = r | 0x40000; p[1] = v; }\nstatic inline void pv(Cu* k, u32 r, u32 v) { u32* p = k->m_8; p[0] = r | 0x40000; p[1] = v; k->m_8 = p + 2; }\n'
for pu in ('pu','pv'):
 for cc in ('if (t->a[i] == 0 || !b) if (t->c[i] == 0) { XX }','if (t->a[i] && b) continue; if (t->c[i]) continue; XX','if ((!t->a[i] || !b) && !t->c[i]) { XX }','if (!(t->a[i] && b)) { if (!t->c[i]) { XX } }'):
  for bb in ('u32 b = m & 1; m >>= 1; ','bool b = m & 1; m >>= 1; ','bool b = (m & 1) != 0; m >>= 1; '):
   for x in ('t->c[i] = 1; %s(k, 5952 + i * 4, 2); %s(k, 5760 + i * 4, 0);','%s(k, 5952 + i * 4, 2); %s(k, 5760 + i * 4, 0); t->c[i] = 1;'):
    O.append((h,'u32 m = t->m_11936; for (u32 i = 0; i < 16; i++) { '+bb+cc.replace('XX',x%(pu,pu))+' }'))
A('00b41084','Cx* t, Cu* k','P2CxP2Cu',O,'void',900)
