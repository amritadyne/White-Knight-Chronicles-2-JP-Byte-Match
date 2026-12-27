// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool_00f763dc { char m_bool; hkBool_00f763dc() {} hkBool_00f763dc(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00f763dc { int m_finishing; };
struct hkThreadMemory_00f763dc { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00f763dc* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00f763dc { hkBaseObject_00f763dc() {} virtual ~hkBaseObject_00f763dc() {} virtual void __first_virtual(); };
struct hkReferencedObject_00f763dc : hkBaseObject_00f763dc {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00f763dc() { m_referenceCount = 1; } 
    hkReferencedObject_00f763dc(hkFinishLoadedObjectFlag_00f763dc) {}
    virtual ~hkReferencedObject_00f763dc() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00f763dc* b = static_cast<hkReferencedObject_00f763dc*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00f763dc* b = static_cast<hkReferencedObject_00f763dc*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00f763dc> struct hkArray_00f763dc { T_00f763dc* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00f763dc() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00f763dc(hkFinishLoadedObjectFlag_00f763dc) {}
  ~hkArray_00f763dc() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00f763dc), 24); }
  T_00f763dc& operator[](int i) { return m_data[i]; } const T_00f763dc& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00f763dc* begin() { return m_data; }
  void pushBack(const T_00f763dc& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00f763dc)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00f763dc { V4 q; void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct AC_00f763dc : hkReferencedObject_00f763dc { u32 m_8; float m_12; u32 z[6]; void* m_40; u32 m_44[3]; float m_56; AC_00f763dc(void* b) __asm__("fn_00f9a088"); virtual void a0(); };
struct DC_00f763dc : AC_00f763dc { float m_60, m_64; int m_68, m_72; void* m_76; hkV_00f763dc m_80, m_96; float m_112, m_116; int m_120; float m_124; float m_128; hkArray_00f763dc<int> m_132; void s1() { m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } void st(int k) { m_120 = k; m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } void in(int) { m_120 = 1; m_12 = 1.0f; m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } void out(int) { m_12 = 0; m_120 = 3; m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; } DC_00f763dc(void* b, hkBool_00f763dc f, void* p); virtual void d0(); };
DC_00f763dc::DC_00f763dc(void* b, hkBool_00f763dc f, void* p) : AC_00f763dc(b) { m_60 = 1.0f; m_64 = 1.0f; m_40 = b; m_68 = 0; m_72 = 0; m_80.set(0, 0, 1.0f, 1.0f); m_76 = p; m_96.set(1.0f, 1.0f, 0, 0); if (f) { m_120 = 1; m_12 = 1.0f; } else { m_120 = 3; m_12 = 0; } m_124 = 0; m_116 = 1.0f; m_112 = 10.0f; m_128 = 0; }
// as ._ZN11DC_00f763dcC1EPv15hkBool_00f763dcS0_ 00f763dc
// as ._ZN11DC_00f763dcC2EPv15hkBool_00f763dcS0_ 00f76ae0
