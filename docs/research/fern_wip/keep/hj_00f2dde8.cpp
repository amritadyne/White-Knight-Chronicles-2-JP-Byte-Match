#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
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
enum Rs { OK_, FAIL_ }; extern "C" { void fn_010140ec(); void fn_01014b68(); void fn_00e875c8(); void fn_010155c0(); void fn_00e795d0(); void fn_00e7a1f8(); void fn_00e74868(); void fn_00e765a0(); void fn_00e74f80(); } typedef void (*Fp)(const void* h, const void* p, void* a, void* b); struct Fe { Fp f0; Fp f1; void* x[9]; void (*m_44)(); u32 y[4]; }; struct Di { u8 z[5808]; Fe m_5808[8]; }; struct In { const Di* m_0; }; struct Hd { u8 m_0, m_1; }; static inline const void* gp(const Hd* h) { switch (h->m_0) { case 2: return (const char*)h + 32; case 4: return (const char*)h + 48; default: return 0; } } static inline bool sm(int t, int k) { return t != k || t == 0; } static inline int ty(const In* i, const Hd* h) { void (*p)() = i->m_0->m_5808[h->m_1].m_44; if (p == fn_010140ec) return 1; if (p == fn_01014b68) return 2; if (p == fn_00e875c8) return 3; if (p == fn_010155c0) return 4; if (p == fn_00e795d0) return 5; if (p == fn_00e7a1f8) return 6; if (p == fn_00e74868) return 7; if (p == fn_00e765a0) return 8; return p == fn_00e74f80 ? 9 : 0; } Rs f(int t, const In* i, void* a, void* b, const Hd* h) { const char* q = (const char*)h; switch (h->m_0) { case 2: q += 32; break; case 4: q += 48; break; default: return FAIL_; } const void* const p = q; const int k = ty(i, h); if (!(t == k && t)) return FAIL_; i->m_0->m_5808[h->m_1].f1(h, p, a, b); return OK_; }
// as ._Z1fiPK2InPvS2_PK2Hd 00f2dde8