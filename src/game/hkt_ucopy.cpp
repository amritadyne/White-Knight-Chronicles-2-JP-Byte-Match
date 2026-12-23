#include "wkc2.h"
inline void* operator new(unsigned int, void* p) throw() { return p; }
struct P2 { u16 a, b;  };
extern "C" P2* fn_00c2ecd4(P2* a, P2* b, P2* out)
{
    for (; a != b; ++a, ++out) new (out) P2(*a);
    return out;
}
extern "C" P2* fn_00c2ed0c(P2* a, P2* b, P2* out)
{
    for (; a != b; ++a, ++out) new (out) P2(*a);
    return out;
}
extern "C" P2* fn_00c2ed44(P2* a, P2* b, P2* out)
{
    for (; a != b; ++a, ++out) new (out) P2(*a);
    return out;
}
extern "C" P2* fn_00c2ed7c(P2* a, P2* b, P2* out)
{
    for (; a != b; ++a, ++out) new (out) P2(*a);
    return out;
}
