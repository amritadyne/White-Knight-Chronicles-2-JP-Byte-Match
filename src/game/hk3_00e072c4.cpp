// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e072c4 { char m_bool; hkBool_00e072c4() {} hkBool_00e072c4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e072c4 { int m_finishing; };
struct hkThreadMemory_00e072c4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e072c4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e072c4 {  virtual ~hkBaseObject_00e072c4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e072c4 : hkBaseObject_00e072c4 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e072c4() { m_referenceCount = 1; } 
    hkReferencedObject_00e072c4(hkFinishLoadedObjectFlag_00e072c4) {}
    virtual ~hkReferencedObject_00e072c4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e072c4* b = static_cast<hkReferencedObject_00e072c4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e072c4* b = static_cast<hkReferencedObject_00e072c4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e072c4> struct hkArray_00e072c4 { T_00e072c4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e072c4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e072c4(hkFinishLoadedObjectFlag_00e072c4) {}
  ~hkArray_00e072c4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e072c4), 24); }
  T_00e072c4& operator[](int i) { return m_data[i]; } const T_00e072c4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e072c4* begin() { return m_data; }
  void pushBack(const T_00e072c4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e072c4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct MSt_00e072c4 { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt_00e072c4* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3_00e072c4 { const char* n; u32 t; u32 w; }; struct E4_00e072c4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt_00e072c4* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3_00e072c4*)p)->n = n; ((E3_00e072c4*)p)->t = tb(); s->m_16 = p + 12; } } static inline void tl(const char* n, const char* m) { MSt_00e072c4* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4_00e072c4* e = (E4_00e072c4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } struct hkIn_00e072c4; struct Fl_00e072c4; struct Co_00e072c4; struct Bc_00e072c4 { virtual ~Bc_00e072c4() {} virtual void b0(); }; struct Rc_00e072c4 : Bc_00e072c4 { u32 y[11]; int m_a, m_b; Rc_00e072c4() { m_a = 0; m_b = 0; } virtual ~Rc_00e072c4() {} virtual void b0(); void rc(const void* b, const hkIn_00e072c4& i, const Fl_00e072c4* f, const void* h, Co_00e072c4& c) __asm__("fn_01056c84"); }; struct Kd_00e072c4 { u32 z[6]; hkBool_00e072c4 m_24; }; extern "C" void fn_00e4f354(const Kd_00e072c4& k, const hkIn_00e072c4& i, const Fl_00e072c4* f, Co_00e072c4& c); struct Wo_00e072c4 { u32 z[21]; const void* m_84; Kd_00e072c4* m_88; u32 y[7]; const Fl_00e072c4* m_120; void ry(const hkIn_00e072c4& i, Co_00e072c4& c) const; };
void Wo_00e072c4::ry(const hkIn_00e072c4& i, Co_00e072c4& c) const { tm("TtworldCastRay"); if (m_88 && !m_88->m_24) fn_00e4f354(*m_88, i, m_120, c); else { Rc_00e072c4 r; r.rc(m_84, i, m_120, 0, c); } tm("Et"); }
// as ._ZNK11Wo_00e072c42ryERK13hkIn_00e072c4R11Co_00e072c4 00e072c4
