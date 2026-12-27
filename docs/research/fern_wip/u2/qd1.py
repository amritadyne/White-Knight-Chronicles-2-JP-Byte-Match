exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Fq { char z[104]; }; struct Ed { char z[1448]; Fq m_1448; u32 m_1552, m_1556; }; extern "C" { void fn_00b33864(Fq*, u8); void fn_00b34424(Ed*, u8); }\n'
for a in ('0','false'):
 for st in ('fn_00b34424','stub_00b34424'):
  for sg in ('u8','bool','int'):
   hh=(h+(stub('void','stub_00b34424','Ed*, u8') if 'stub' in st else '')).replace(', u8)',', %s)'%sg)
   O.append((hh,'if (p->m_1556 == 0) { %s(p, 0); p->m_1556 = p->m_1552; } fn_00b33864(&p->m_1448, 1); p->m_1556 = 0;'%st))
   O.append((hh,'if (p->m_1556 != 0) { fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; } else { %s(p, 0); p->m_1556 = p->m_1552; fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; }'%st))
   O.append((hh+'static inline void go(Ed* p) { if (p->m_1556) { fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; } }\n','if (p->m_1556 == 0) { %s(p, 0); p->m_1556 = p->m_1552; } go(p);'%st))
   O.append((hh+'static inline void go(Ed* p) { if (p->m_1556) fn_00b33864(&p->m_1448, 1); p->m_1556 = 0; }\n','if (p->m_1556 == 0) { %s(p, 0); p->m_1556 = p->m_1552; } go(p);'%st))
A('00b34598','Ed* p','P2Ed',O,'void',600)
O=[]
h='struct Tk { u64 m_0; u16 m_8, m_10; u32 m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32, m_36; u64 m_40; u64 m_48, m_56; char y[192]; }; extern "C" { void* fn_00bc80a0(void*, int, u32); extern char g_01333580_[]; extern u32 g_0000d510_ __asm__("_binary_x"); }\n'
h='struct Tk { u64 m_0; u16 m_8, m_10; u32 m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32, m_36; u64 m_40; u64 m_48, m_56; char y[192]; }; extern "C" { void* fn_00bc80a0(void*, int, u32); extern char g_01333580_[]; extern char g_0000d510_[]; }\n'
for b in ('fn_00bc80a0(t, 0, 256); t->m_0 = (u32)g_01333580_ | 0; t->m_8 = ((u32)g_0000d510_ + 15) >> 4; t->m_10 = 16; t->m_12 = 0; t->m_16 = 1; t->m_20 = 128; t->m_28 = 2816; t->m_30 = 0; t->m_36 = 0; t->m_48 = (u64)64 << 32 | (u32)b; t->m_56 = (u64)15232 << 32 | (u32)a;','__builtin_memset(t, 0, 256); t->m_0 = (u32)g_01333580_; t->m_8 = ((u32)g_0000d510_ + 15) / 16; t->m_10 = 16; t->m_16 = 1; t->m_20 = 128; t->m_12 = 0; t->m_36 = 0; t->m_30 = 0; t->m_28 = 2816; t->m_56 = 0x3b8000000000ull | (u32)a; t->m_48 = 0x4000000000ull | (u32)b;'):
  O.append((h,b))
A('00b34634','Tk* t, void* a, void* b','P2TkPvS1_',O,'void',900)
