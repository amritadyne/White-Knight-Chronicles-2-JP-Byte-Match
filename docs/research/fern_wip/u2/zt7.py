exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
FF='typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pq& p) { return *(const u64*)&p; }\nstatic inline u64 F5(const Pq& p) { return *(const ua*)&p; }\n'
# 5b554
O=[]
h='struct Pq { int a, b; }; '+FF+'struct Ob; struct Ar { int m_0; int m_4; int m_8, m_12; Ob* m_16; }; struct Bk { int m[13]; }; struct Ob { char z[20]; int m_20; Bk m_24; char w[200]; void (*m_276)(Ar*); char w2[12]; Ob* m_292; int m_296; int m_300, m_304; }; struct Iq { Pq a; int c, d; int e; int f; int g[3]; Ob* h; }; struct Vt { int z[4]; Ob* (*m_16)(u32, u64); void (*m_20)(Pq*, u32, Ob*); }; extern "C" { extern const Vt g_01354784_; extern u32 g_015349d0_[]; }\n'+stub('void','stub_00a56ef8','Bk*, int, Iq*')
for ky in ('Pq k; k.a = b->m_300; k.b = b->m_304;','Pq k = { b->m_300, b->m_304 };'):
 for ip in ('Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); q.a.a = i.a; q.a.b = i.b;','Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); q.a = i;'):
  for cp in ('Ar c = *o; c.m_16 = b->m_292; b->m_276(&c);','Ar c; c = *o; c.m_16 = b->m_292; fn(&c);'):
   for dc in ('Iq q;',):
    pre='void (*fn)(Ar*) = b->m_276; ' if 'fn(' in cp else ''
    cond='if (fn)' if pre else 'if (b->m_276)'
    O.append((h,'Ob* b = o->m_16; if (!b) return; %s %s q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = b->m_292; if (o->m_4 == 1) { %s Ob* t = g_01354784_.m_16(g_015349d0_[1], F2(k)); if (!t) return; b->m_296 = o->m_0; if (t->m_20 < 0) stub_00a56ef8(&t->m_24, 0, &q); } else b->m_296 = o->m_0; %s%s { %s }'%(dc,ip,ky,pre,cond,cp)))
O2=[]
for T in ('int','Ob*'):
 for sg in (0,1):
  for od in ('q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = b->m_292;','q.f = 0; q.c = b->m_300; q.d = b->m_304; q.h = b->m_292;'):
   for fn in (0,1):
    a=O[4][0].replace('Ob* m_292',T+' m_292').replace('Ob* h; }',T+' h; }')
    if sg: a=a.replace('int m_300, m_304;','u32 m_300, m_304;').replace('int c, d;','u32 c, d;')
    e='void (*fn)(Ar*) = b->m_276; if (fn) { c = *o; c.m_16 = (Ob*)b->m_292; fn(&c); }' if fn else 'if (b->m_276) { c = *o; c.m_16 = (Ob*)b->m_292; b->m_276(&c); }'
    O2.append((a,'Iq q; Ar c; Pq i; Pq k; Ob* b = o->m_16; if (!b) return; g_01354784_.m_20(&i, g_015349d0_[0], b); q.a.a = i.a; q.a.b = i.b; %s if (o->m_4 == 1) { k.a = b->m_300; k.b = b->m_304; Ob* t = g_01354784_.m_16(g_015349d0_[1], F2(k)); if (!t) return; b->m_296 = o->m_0; if (t->m_20 < 0) stub_00a56ef8(&t->m_24, 0, &q); } else b->m_296 = o->m_0; %s'%(od,e)))
A('00a5b554','Ar* o','P2Ar',O2,'void',1100)
