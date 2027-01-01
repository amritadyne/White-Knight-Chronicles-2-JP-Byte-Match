// Unimplemented animation call: reports it through the error sink.
#include "wkc2.h"
struct Base { virtual void v0(); };
struct Err : Base { void* w; u32 x; Err(char* b, int n) __asm__("fn_00bc3aa0"); virtual ~Err() __asm__("fn_00bc3ad0"); Err& operator<<(const char* s) __asm__("fn_00bc3ab0"); };
struct ErrStream : Err { ErrStream(char* b, int n) __asm__("fn_00bc3aa0"); virtual void e0(); };
struct Sink { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, u32 id, const char* s, const char* f, int l); };
extern Sink* g_01558b94;
extern "C" void fn_00bdd59c(void*)
{
    char buf[512]; ErrStream os(buf, 512); os << "samplePartialPose not implemented for this type of animation";
    if (g_01558b94->message(3, 0x54e32123, buf, "D:/project/PS3/havok/hk660r1_SDK310/Source/Animation/Animation/Animation/hkaAnimation.inl", 27)) { __asm__ volatile("tw 31,1,1"); }
}
