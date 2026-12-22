#include "wkc2.h"
struct hkThreadMemory { virtual void* alignedAllocate(int align, int n, int cls); virtual void alignedFree(void* p); void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
struct S_00cd8218 { int pad[16 / 4]; char* p; };
extern "C" void fn_00cd8218(S_00cd8218* self)
{
    hkThreadMemory__s_threadMemoryInstance->alignedFree(self->p);
}
struct S_00cd8650 { int pad[16 / 4]; char* p; };
extern "C" void fn_00cd8650(S_00cd8650* self)
{
    hkThreadMemory__s_threadMemoryInstance->alignedFree(self->p);
}
struct S_00ca3724 { int pad[0 / 4]; char* p; };
extern "C" void fn_00ca3724(S_00ca3724* self)
{
    hkThreadMemory__s_threadMemoryInstance->alignedFree(self->p);
}
struct S_00ca3afc { int pad[0 / 4]; char* p; };
extern "C" void fn_00ca3afc(S_00ca3afc* self)
{
    hkThreadMemory__s_threadMemoryInstance->alignedFree(self->p);
}
