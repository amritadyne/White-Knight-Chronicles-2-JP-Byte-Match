#include <altivec.h>
typedef vector float V4;
struct hkBool_00e427ac { char m_bool; hkBool_00e427ac() {} hkBool_00e427ac(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e427ac { int m_finishing; };
struct hkThreadMemory_00e427ac { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e427ac* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e427ac {  virtual ~hkBaseObject_00e427ac() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e427ac : hkBaseObject_00e427ac {
    unsigned short m_memSizeAndFlags; unsigned short m_referenceCount;
    hkReferencedObject_00e427ac() { m_referenceCount = 1; } 
    hkReferencedObject_00e427ac(hkFinishLoadedObjectFlag_00e427ac) {}
    virtual ~hkReferencedObject_00e427ac() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e427ac* b = static_cast<hkReferencedObject_00e427ac*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (unsigned short)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e427ac* b = static_cast<hkReferencedObject_00e427ac*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e427ac> struct hkArray_00e427ac { T_00e427ac* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e427ac() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e427ac(hkFinishLoadedObjectFlag_00e427ac) {}
  ~hkArray_00e427ac() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e427ac), 24); }
  T_00e427ac& operator[](int i) { return m_data[i]; } const T_00e427ac& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e427ac* begin() { return m_data; }
  void pushBack(const T_00e427ac& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e427ac)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e427ac { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; q = t.q; t.r[3] = d; } };
struct Bb_00e427ac { unsigned long long x[4] __attribute__((aligned(16))); }; struct Tm_00e427ac { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* al(int n); virtual void fr(void* p); int z[3]; char* m_16; int y; char* m_24; char* m_28; void dc(void* p, int n, int k) __asm__("fn_00c8f930"); char* gt(int n) { char* r = m_16; char* e = n + r; if ((unsigned int)m_28 < (unsigned int)e) return (char*)al(n); m_16 = e; return r; } void rl(void* p) { m_16 = (char*)p; if ((int)m_24 == (int)p) fr(m_24); } }; extern __thread Tm_00e427ac* tls_m __asm__("hkThreadMemory__s_threadMemoryInstance"); struct Ph_00e427ac { unsigned int z[4]; struct Cl_00e427ac { void* m_0; unsigned int y[4]; unsigned int m_20; } m_16; unsigned int y[2]; Bb_00e427ac m_48; }; struct Wd_00e427ac { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void rm(Ph_00e427ac** p, int n, struct Si_00e427ac* s, int k); }; struct Pr_00e427ac { unsigned int a, b; }; struct Ar_00e427ac { Pr_00e427ac* d; int n; int c; void rel() { if (c >= 0) tls_m->dc(d, c * 8, 24); } Ar_00e427ac() { d = 0; n = 0; c = 0x80000000; } ~Ar_00e427ac() { if (c >= 0) tls_m->dc(d, c * 8, 24); } }; struct La_00e427ac : Ar_00e427ac { Pr_00e427ac* s; La_00e427ac(int k) { Pr_00e427ac* q = (Pr_00e427ac*)tls_m->gt((k * 8 + 16) & ~15); d = q; c = k | 0x80000000; s = q; } ~La_00e427ac() { tls_m->rl(s); } }; struct Bp_00e427ac { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void ro(unsigned int* h, const Bb_00e427ac& b, La_00e427ac& o); }; extern "C" void fn_01056c54(void* f, Pr_00e427ac* p, int n, void* k); extern "C" void fn_00dfab38(void* m, Ph_00e427ac** p, int n); struct Si_00e427ac { unsigned int z[2]; Wd_00e427ac* m_8; unsigned int y[18]; Bp_00e427ac* m_84; unsigned int x[2]; void* m_96; unsigned int w0[4]; struct Mz_00e427ac { void ad(Ph_00e427ac** p, int n) __asm__("fn_00dfab38"); }* m_116; struct Fi_00e427ac { unsigned int z[2]; unsigned int m_8; }* m_120; unsigned int w[183]; int m_856; void rp(Ph_00e427ac* p); };
void Si_00e427ac::rp(Ph_00e427ac* p) { Ph_00e427ac::Cl_00e427ac& c = p->m_16; if (c.m_0) { La_00e427ac a(m_856); fn_00dfab38(m_116, &p, 1); Bb_00e427ac b = p->m_48; m_84->ro(&c.m_20, b, a); if (a.n > 0) fn_01056c54(m_96, a.d, a.n, m_120 ? &m_120->m_8 : 0); } }
// as ._ZN11Si_00e427ac2rpEP11Ph_00e427ac 00e427ac
