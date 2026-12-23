#include "wkc2.h"
struct hkThreadMemory { virtual void* alignedAllocate(int align, int n, int cls); virtual void alignedFree(void* p); void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
struct S_00ca3724 { char* p; };
extern "C" void fn_00ca3724(S_00ca3724* self)
{
    hkThreadMemory__s_threadMemoryInstance->alignedFree(self->p);
}
struct S_00ca3afc { char* p; };
extern "C" void fn_00ca3afc(S_00ca3afc* self)
{
    hkThreadMemory__s_threadMemoryInstance->alignedFree(self->p);
}
