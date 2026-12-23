#include "wkc2.h"
struct hkThreadMemory { virtual void* alignedAllocate(int align, int n, int cls); virtual void alignedFree(void* p); void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
struct S_00ca3694 { char* m_buf; int m_4; int m_8; int m_size; int m_16; int m_20; };
extern "C" void fn_00ca3694(S_00ca3694* self, int n)
{
    self->m_buf = (char*)hkThreadMemory__s_threadMemoryInstance->alignedAllocate(64, n, 27);
        self->m_4 = 0;
    self->m_8 = 0;
    self->m_size = n;
    self->m_16 = -1;
    self->m_20 = -1;
}
struct S_00ca3a6c { char* m_buf; int m_4; int m_8; int m_size; int m_16; int m_20; };
extern "C" void fn_00ca3a6c(S_00ca3a6c* self, int n)
{
    self->m_buf = (char*)hkThreadMemory__s_threadMemoryInstance->alignedAllocate(64, n, 27);
        self->m_4 = 0;
    self->m_8 = 0;
    self->m_size = n;
    self->m_16 = -1;
    self->m_20 = -1;
}
