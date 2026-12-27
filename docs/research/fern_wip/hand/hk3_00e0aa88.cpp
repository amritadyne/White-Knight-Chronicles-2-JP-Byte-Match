// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e0aa88 { char m_bool; hkBool_00e0aa88() {} hkBool_00e0aa88(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e0aa88 { int m_finishing; };
struct hkThreadMemory_00e0aa88 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e0aa88* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e0aa88 {  virtual ~hkBaseObject_00e0aa88() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e0aa88 : hkBaseObject_00e0aa88 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e0aa88() { m_referenceCount = 1; } 
    hkReferencedObject_00e0aa88(hkFinishLoadedObjectFlag_00e0aa88) {}
    virtual ~hkReferencedObject_00e0aa88() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e0aa88* b = static_cast<hkReferencedObject_00e0aa88*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e0aa88* b = static_cast<hkReferencedObject_00e0aa88*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e0aa88> struct hkArray_00e0aa88 { T_00e0aa88* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e0aa88() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e0aa88(hkFinishLoadedObjectFlag_00e0aa88) {}
  ~hkArray_00e0aa88() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e0aa88), 24); }
  T_00e0aa88& operator[](int i) { return m_data[i]; } const T_00e0aa88& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e0aa88* begin() { return m_data; }
  void pushBack(const T_00e0aa88& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e0aa88)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e0aa88 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e0aa88* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e0aa88 { const char* n; u32 t; u32 w; }; struct E4_00e0aa88 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e0aa88* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e0aa88*)p)->n = n; ((E3_00e0aa88*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e0aa88* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e0aa88* e = (E4_00e0aa88*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct Wo_00e0aa88; struct Me_00e0aa88 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void a17(); virtual void a18(); virtual void a19(); virtual void a20(); virtual void a21(); virtual void a22(); virtual void a23(); virtual void a24(); virtual void a25(); virtual hkBool_00e0aa88 av(u32 n); }; extern Me_00e0aa88* g_01557290; enum Rs { R0, R1, R4 = 0x7fffffff, R5 = 0xffffffff }; struct Si_00e0aa88 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual Rs st(float t); }; struct Wd_00e0aa88 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void fr(Wo_00e0aa88* w); u32 z; u32 m_8; }; struct Bd_00e0aa88 { virtual void b0(); virtual void b1(); virtual void b2(); virtual void b3(); virtual void b4(); virtual void b5(); virtual void b6(); virtual void b7(); virtual void b8(); virtual void rn(int a, int b); u32 z[5]; u8 m_24; }; extern "C" { void fn_00c924ac(); void fn_00c918a4(); } struct Wo_00e0aa88 { u32 z[2]; Si_00e0aa88* m_8; u32 y[17]; Wd_00e0aa88* m_80; u32 x; Bd_00e0aa88* m_88; u8 m_92; u32 w[22]; int m_184; Rs st(float t); void ck() { if (m_80) { Wd_00e0aa88* w = m_80; if (!g_01557290->av(w->m_8)) { tm("TtWatchDog:FreeMem"); w->fr(this); tm("Et"); } } } };
Rs Wo_00e0aa88::st(float t) { fn_00c924ac(); m_184++; Rs r = m_8->st(t); if (r == R0) { ck(); } if (m_88) { if (m_92) m_88->rn(0, 0); else m_88->m_24 = 1; } m_184--; fn_00c918a4(); return r; }
// as ._ZN11Wo_00e0aa882stEf 00e0aa88
