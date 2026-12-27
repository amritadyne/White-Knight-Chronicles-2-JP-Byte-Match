// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e715e4 { char m_bool; hkBool_00e715e4() {} hkBool_00e715e4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e715e4 { int m_finishing; };
struct hkThreadMemory_00e715e4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void freeStack(void* p) __asm__("fn_00c90708"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory_00e715e4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e715e4 {  virtual ~hkBaseObject_00e715e4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e715e4 : hkBaseObject_00e715e4 {
    unsigned short m_memSizeAndFlags; unsigned short m_referenceCount;
    hkReferencedObject_00e715e4() { m_referenceCount = 1; } 
    hkReferencedObject_00e715e4(hkFinishLoadedObjectFlag_00e715e4) {}
    virtual ~hkReferencedObject_00e715e4() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e715e4* b = static_cast<hkReferencedObject_00e715e4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (unsigned short)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e715e4* b = static_cast<hkReferencedObject_00e715e4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e715e4> struct hkArray_00e715e4 { T_00e715e4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e715e4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e715e4(hkFinishLoadedObjectFlag_00e715e4) {}
  ~hkArray_00e715e4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e715e4), 24); }
  T_00e715e4& operator[](int i) { return m_data[i]; } const T_00e715e4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e715e4* begin() { return m_data; }
  void pushBack(const T_00e715e4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e715e4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct Mo_00e715e4 { unsigned char z[18]; unsigned char m_18; }; struct En_00e715e4 { unsigned int z[12]; Mo_00e715e4* m_48; }; struct Cm_00e715e4 { unsigned char m_0; En_00e715e4* m_4; int m_8; unsigned int y; }; struct IP_00e715e4 { void a(En_00e715e4* e) __asm__("fn_00e3f568"); void b(En_00e715e4* e) __asm__("fn_00e3f518"); void p(const char* d, int n); };
void IP_00e715e4::p(const char* d, int n) { const Cm_00e715e4* c = (const Cm_00e715e4*)d; const Cm_00e715e4* const e = (const Cm_00e715e4*)(d + n); while (c < e) { switch (c->m_0) { case 0: { En_00e715e4* x = c->m_4; const int f = c->m_8; a(x); c++; x->m_48->m_18 |= f; break; } case 1: { En_00e715e4* x = c->m_4; b(x); c++; break; } default: return; } } }
// as ._ZN11IP_00e715e41pEPKci 00e715e4
