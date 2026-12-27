// flags: -O3 -fno-strict-aliasing -fno-exceptions
// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00c9fc28 { char m_bool; hkBool_00c9fc28() {} hkBool_00c9fc28(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00c9fc28 { int m_finishing; };
struct hkThreadMemory_00c9fc28 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00c9fc28* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00c9fc28 {  virtual ~hkBaseObject_00c9fc28() ; virtual void __first_virtual(); };
struct hkReferencedObject_00c9fc28 : hkBaseObject_00c9fc28 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00c9fc28() { m_referenceCount = 1; } 
    hkReferencedObject_00c9fc28(hkFinishLoadedObjectFlag_00c9fc28) {}
    virtual ~hkReferencedObject_00c9fc28() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00c9fc28* b = static_cast<hkReferencedObject_00c9fc28*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00c9fc28* b = static_cast<hkReferencedObject_00c9fc28*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00c9fc28> struct hkArray_00c9fc28 { T_00c9fc28* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00c9fc28() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00c9fc28(hkFinishLoadedObjectFlag_00c9fc28) {}
  ~hkArray_00c9fc28() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00c9fc28), 24); }
  T_00c9fc28& operator[](int i) { return m_data[i]; } const T_00c9fc28& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00c9fc28* begin() { return m_data; }
  void pushBack(const T_00c9fc28& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00c9fc28)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct SW_00c9fc28 : hkReferencedObject_00c9fc28 { virtual void s0(); virtual int write(const void* b, int n); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n);
static inline void sx(char& a, char& b) { char t = a; a = b; b = t; }
struct OA_00c9fc28 : hkReferencedObject_00c9fc28 { SW_00c9fc28* m_w; hkBool_00c9fc28 m_sw; void w(s32 f); void g(const void* p, int es, int n); };
void OA_00c9fc28::w(s32 f) { g(&f, 4, 1); }
inline void OA_00c9fc28::g(const void* d, int es, int n) { if (!m_sw) { m_w->write(d, es * n); return; } struct { char x[512]; } bs; char* b = bs.x; int k = 512; const char* s = (const char*)d; int len = es * n; int rem = len % 512; int hr = rem / es; int h = k / es; while (len > 0) { if (len < 512) { k = rem; h = hr; } fn_00c86d2c(b, s, k); switch (es) { case 2: { char* p = (char*)b; for (int i = 0; i < h; ++i) { sx(p[0], p[1]); p += 2; } } break;
case 4: { char* p = (char*)b; for (int i = 0; i < h; ++i) { sx(p[0], p[3]); sx(p[1], p[2]); p += 4; } } break;
case 8: { char* p = (char*)b; for (int i = 0; i < h; ++i) { sx(p[0], p[7]); sx(p[1], p[6]); sx(p[2], p[5]); sx(p[3], p[4]); p += 8; } } break; } m_w->write(b, k); s += k; len -= k; } }
// as ._ZN11OA_00c9fc281wEi 00c9fc28
