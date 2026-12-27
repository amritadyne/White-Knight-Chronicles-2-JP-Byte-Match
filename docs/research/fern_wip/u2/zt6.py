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
IL='static inline Pq gi(Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); return i; }\nstatic inline Ob* fo(int a, int b) { Pq k; k.a = a; k.b = b; return g_01354784_.m_16(g_015349d0_[1], F2(k)); }\nstatic inline Ob* fp(Pq k) { return g_01354784_.m_16(g_015349d0_[1], F2(k)); }\nstatic inline void gj(Pq* o, Ob* b) { Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); o->a = i.a; o->b = i.b; }\n'
for g in ('q.a = gi(b);','Pq i = gi(b); q.a = i;','Pq i = gi(b); q.a.a = i.a; q.a.b = i.b;','gj(&q.a, b);','Pq i; g_01354784_.m_20(&i, g_015349d0_[0], b); q.a.a = i.a; q.a.b = i.b;'):
 for t in ('Ob* t = fo(b->m_300, b->m_304);','Pq k; k.a = b->m_300; k.b = b->m_304; Ob* t = g_01354784_.m_16(g_015349d0_[1], F2(k));'):
  for Cc in ('q.c = b->m_300; q.d = b->m_304; q.f = 0; q.h = b->m_292;','*(Pq*)&q.c = *(Pq*)&b->m_300; q.f = 0; q.h = b->m_292;'):
   for tt in ('Ob*','void*'):
    O2.append((O[4][0].replace('Ob* h; }',tt+' h; }').replace('Ob* m_292',tt+' m_292')+IL,'Ob* b = o->m_16; if (!b) return; Iq q; %s %s if (o->m_4 == 1) { %s if (!t) return; b->m_296 = o->m_0; if (t->m_20 < 0) stub_00a56ef8(&t->m_24, 0, &q); } else b->m_296 = o->m_0; void (*fn)(Ar*) = b->m_276; if (fn) { Ar c; c = *o; c.m_16 = (Ob*)b->m_292; fn(&c); }'%(g,Cc,t)))
A('00a5b554','Ar* o','P2Ar',O2,'void',1100)
# 57348
O=[]
h='''struct Bl { char z[160]; }; struct Ob { int m_0; int m_4; char m_8[16]; int m_24, m_28; char m_32; char y[15]; int m_48; int m_52; int m_56[16]; char m_120[17]; char m_137; char y2[18]; char m_156[116]; int m_272, m_276, m_280; char y3[12]; }; struct Tb { char z[228]; char m_228[116]; char w[32]; };
extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); unsigned int strlen(const char*); void* fn_00bc8af0(void*, const void*, unsigned int); }
'''+X('void','00a33aa8','Tb*')
h=h.replace('fn_00bc8af0','strncpy').replace('void* strncpy(void*, const void*','char* strncpy(char*, const char*')
for c in ('strncpy','memmove'):
 for z in ('o->m_120[0] = 0','*o->m_120 = 0'):
  for lp in ('for (int i = 0; i < 16; i++) o->m_56[i] = 0;','__builtin_memset(o->m_56, 0, 64);',' '.join('o->m_56[%d] = 0;'%i for i in range(16))):
   for od in ('o->m_0 = 1; o->m_52 = d;','o->m_52 = d; o->m_0 = 1;'):
    hh_=h if c=='strncpy' else h.replace('char* strncpy(char*, const char*','void* memmove(void*, const void*')
    O.append((hh_,'Tb t; memset(o, 0, 296); fn_00a33aa8(&t); memcpy(o->m_156, t.m_228, 116); %s if (a) %s(o->m_120, a, strlen(a) + 1); else %s; o->m_272 = 256; %s o->m_4 = 1; o->m_137 = 0; %s(o->m_8, b, strlen(b) + 1); o->m_32 = 0; o->m_276 = 0; o->m_24 = c; o->m_28 = 0; o->m_48 = 0; o->m_280 = 0;'%(od,c,z,lp,c)))
A('00a57348','Ob* o, const char* a, const char* b, int c, int d','P2ObPKcS2_ii',O,'void',1100)
