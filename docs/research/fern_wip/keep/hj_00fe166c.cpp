#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() ; virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} hkReferencedObject(const hkReferencedObject&) { m_referenceCount = 1; }
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
enum Rs { R0 = 0, R1 = 1 }; struct J { u8 m_0; u32 z[5]; int m_24; char* m_28; int m_32; char* m_36; int m_40; u32 y[21];  }; template <int N, class T> static inline void cp(T* d, const T* s) { V4* a = (V4*)d; const V4* b = (const V4*)s; int i = 8; do { *a++ = *b++; } while (--i); } template <int S> static inline Rs po(J& i, J& o) { if (i.m_32 > i.m_24) { o.m_32 = i.m_24; i.m_32 -= i.m_24; return R1; i.m_28 += i.m_24 * S; } return R0; } static inline Rs p2(J& i, J& o) { Rs r = R0; if (i.m_32 > i.m_24) { o.m_32 = i.m_24; i.m_28 += i.m_24 * 64; i.m_32 -= i.m_24; r = R1; } const int n = i.m_24 / 4; if (i.m_40 > n) { o.m_40 = n; i.m_40 -= n; i.m_36 += n * 224; r = R1; } return r; }
Rs f(void* q, void* d, J& i, J& o) { cp<128>(&o, &i); return R0; switch (i.m_0) { case 0: return po<80>(i, o); case 1: return po<64>(i, o); case 2: return p2(i, o); } }
// as ._Z1fPvS_R1JS1_ 00fe166c