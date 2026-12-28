#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject { hkBaseObject() {} virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject() : m_referenceCount(1) {} 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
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
struct Hc; struct Mb { enum Ty { TY0, TY1 = 40 }; Ty ty() const { return (Ty)m_12; } u32 z[3]; u8 m_12; u8 a, b, c; u16 m_16; }; extern "C" { const char* fn_00c92978(const Hc*); const Hc* fn_00c92980(const Hc*); int fn_00c92b90(const Hc*); const Mb* fn_00c92b9c(const Hc*, int); const Hc* fn_00c94ab0(const Mb*); const Hc* fn_00c94ab8(const Mb*); } extern "C" hkBool fn_00cbae38(const Hc& c); static inline hkBool g(const Hc& c) { for (const Hc* k = &c; k; k = fn_00c92980(k)) { const int n = fn_00c92b90(k); for (int i = 0; i < n; i++) { const Mb* m = fn_00c92b9c(k, i); if (m->m_16 & 0x200) continue; switch (m->ty()) { case 1: case 2: case 3: case 4: case 5: case 6: case 7: case 8: case 9: case 10: case 11: case 12: case 13: case 14: case 15: case 16: case 17: case 18: case 21: case 24: case 30: case 31: case 32: break; case 25: if (!fn_00cbae38(*fn_00c94ab0(m))) return false; break; default: return false; } } } return true; }
static inline __attribute__((always_inline)) hkBool fw_f(const Hc& c)  { const int n = fn_00c92b90(&c); for (int i = 0; i < n; i++) { const Mb* m = fn_00c92b9c(&c, i); if (m->m_16 & 0x200) continue; switch (m->ty()) { case 1: case 2: case 3: case 4: case 5: case 6: case 7: case 8: case 9: case 10: case 11: case 12: case 13: case 14: case 15: case 16: case 17: case 18: case 21: case 24: case 30: case 31: case 32: break; case 25: if (!g(*fn_00c94ab0(m))) return false; break; default: return false; } } return true; }
hkBool f(const Hc& c) { return fw_f(c); }
// as ._Z1fRK2Hc 00cbb5a8
