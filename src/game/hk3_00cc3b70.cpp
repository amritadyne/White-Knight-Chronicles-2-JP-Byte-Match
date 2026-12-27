// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00cc3b70 { char m_bool; hkBool_00cc3b70() {} hkBool_00cc3b70(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00cc3b70 { int m_finishing; };
struct hkThreadMemory_00cc3b70 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00cc3b70* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00cc3b70 {  virtual ~hkBaseObject_00cc3b70() {} virtual void __first_virtual(); };
struct hkReferencedObject_00cc3b70 : hkBaseObject_00cc3b70 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00cc3b70() { m_referenceCount = 1; } 
    hkReferencedObject_00cc3b70(hkFinishLoadedObjectFlag_00cc3b70) {}
    virtual ~hkReferencedObject_00cc3b70() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00cc3b70* b = static_cast<hkReferencedObject_00cc3b70*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00cc3b70* b = static_cast<hkReferencedObject_00cc3b70*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00cc3b70> struct hkArray_00cc3b70 { T_00cc3b70* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00cc3b70() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00cc3b70(hkFinishLoadedObjectFlag_00cc3b70) {}
  ~hkArray_00cc3b70() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00cc3b70), 24); }
  T_00cc3b70& operator[](int i) { return m_data[i]; } const T_00cc3b70& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00cc3b70* begin() { return m_data; }
  void pushBack(const T_00cc3b70& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00cc3b70)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
extern "C" void fn_00c86b30(void* p, int c, int n); struct Os_00cc3b70 { int w(const void* p, int n) __asm__("fn_00ca21a0"); }; int wr(Os_00cc3b70*, const void*, int) __asm__("fn_00ca21a0"); static inline void wr3(Os_00cc3b70* o, const void* p, int n) { o->w(p, n); } template <class T_00cc3b70> static inline void wr2(Os_00cc3b70& o, const T_00cc3b70& t) { o.w(&t, sizeof(T_00cc3b70)); } static inline u16 sw(int v) { return (u16)(((v & 255) << 8) | ((v >> 8) & 255)); } 
bool f_00cc3b70(u8* p, Os_00cc3b70* o, int w, int h) { struct H_00cc3b70 { u8 a, b, c, d[9]; u16 w, h; u8 bp, ds; } b; fn_00c86b30(&b, 0, 18); b.c = 2; b.h = sw(h); b.w = sw(w); u8* q = p; for (int y = 0; y < h; y++) { for (int x = 0; x < w; x++) { u8* c = q + y * w * 4 + x * 4; const u8 r = c[0]; const u8 g = c[1]; const u8 l = c[2]; const u8 a = c[3]; c[0] = a; c[1] = l; c[2] = g; c[3] = r; } } b.bp = 32; o->w(&b, 18); o->w(p, w * 4 * h); return true; }
// as ._Z10f_00cc3b70PhP11Os_00cc3b70ii 00cc3b70
