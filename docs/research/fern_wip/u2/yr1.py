exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
def base(att,ctor,extra=''): return '''typedef u8 V16 __attribute__((vector_size(16)));
struct At { int a, b, c; int y; s64 d; int e; void st(const At& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } };
extern "C" { int fn_00aceee0(s64); }
struct Op { int m_0; %s int m_4; u32 m_8; int m_12; At m_16; s64 m_48, m_56, m_64, m_72; void* m_80; u16 m_84; %s };
struct Cx { int m_0; char z[32]; Op* m_36; char y[24]; };
struct Ga { volatile u32 m_0; int m_4; At m_8; }; extern "C" { extern Ga g_0153d208_; extern At g_0153d210_; }
%s'''%(att,ctor,extra)
O=[]
Z=['Op() { __builtin_memset(this, 0, 88); m_8 = 0; m_80 = 0; m_84 = 0; m_12 = fn_00aceee0(0); }','Op() { __builtin_memset(this, 0, 80); m_8 = 0; m_80 = 0; m_84 = 0; m_12 = fn_00aceee0(0); }','Op() : m_0(0), m_4(0) { __builtin_memset(this, 0, 80); m_80 = 0; m_84 = 0; m_8 = 0; m_12 = fn_00aceee0(0); }']
AL16=' __attribute__((aligned(16)))'
for z in Z:
  ex='struct Tx { char z[36]; Op* m_36; }; struct Fd { char z[36]; Op* m_36; };\nstatic int __attribute__((noinline)) stub_00aceee0(s64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\nextern "C" int fn_00acc2d0(void*, Fd*, void*, void*, void*);\n'
  for at in ('','A'):
   h=base('',z,ex.replace('stub_00','stub_00')).replace('struct Op {','struct Op {')
   h=h.replace('u16 m_84;','u16 m_84;')
   h=h.replace('fn_00aceee0(0)','stub_00aceee0(0)').replace('extern "C" { int fn_00aceee0(s64); }\n','static int __attribute__((noinline)) stub_00aceee0(s64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\n').replace('static int __attribute__((noinline)) stub_00aceee0(s64) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\nextern "C" int fn_00acc','extern "C" int fn_00acc')
   if at: h=h.replace('int m_0;  int m_4','int m_0 __attribute__((aligned(16))); int m_4')
   O.append((h,'Op o; o.m_8 = (u32)d; o.m_16.st(g_0153d210_); o.m_0 = 8; o.m_12 = stub_00aceee0((u32)d); Op* s = f->m_36; f->m_36 = &o; o.m_80 = e; fn_00acc2d0(p, f, b, c, d); f->m_36 = s; return o.m_4;'))
O+=[(a,b.replace('Op* s = f->m_36; f->m_36 = &o; o.m_80 = e;',x)) for a,b in O[:3] for x in ('o.m_80 = e; Op* s = f->m_36; f->m_36 = &o;','Op* s = f->m_36; o.m_80 = e; f->m_36 = &o;')]
A('00acc3c0','void* p, Fd* f, void* b, void* c, void* d, void* e','PvP2FdS_S_S_S_',O,'int',1200)
