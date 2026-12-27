exec(open(__import__('os').environ['S']+'/u2/i7.py').read().split("for ty,m,t in (('u64'")[0].replace("void','stub_00a3d000'","int','stub_00a3d000'"))
W=W.replace('static void __attribute__((noinline)) stub_00a3d000(Ws*) { __asm__ volatile ("" : : : "memory"); }','static int __attribute__((noinline)) stub_00a3d000(Ws*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }')
E3='*h = 0; Tm* t = stub_00a3e058(); if (!t) return 3; if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; u32 r = g_0153165c_->m_8(&t->m_8, k, &t->m_28, &t->m_12, &t->m_32); if (r) { stub_00a3de38(t); return r; } *h = t; t->m_4 = 1; return r;'
D2=stub('int','stub_00a3d0cc','int, int, int')
print(W[:900])
for sd in ('struct Sd { double d; };','struct Sd { float a[2]; };','struct Sd { float a, b; };','union Sd { double d; u64 v; };','struct Sd { union { double d; u64 v; }; };','struct Sd { float a; u32 b; };','struct Sd { u32 b; float a; };','typedef int Sx __attribute__((vector_size(8))); struct Sd { Sx x; };'):
  print(sd)
  o2=[(FF('Sd','Sd',sd)+W,x) for x in (E,E3)]
  go('00a3e0ac','Tm** h, Sd k, void* a, const Ws* w','PP2Tm2SdPvPK2Ws',o2,'u32',400)
  o3=[(DV+FF('Sd','Sd',sd)+IN+d,B) for d in (D1,D2)]
  go('00a3da6c','Dv* d, Sd k, void* a, void* b, void* c, int* o','P2Dv2SdPvS1_S1_Pi',o3,'u32',400)
