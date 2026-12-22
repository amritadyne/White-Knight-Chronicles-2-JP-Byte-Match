// for: 1027304 10564d0
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
// as ._ZN11Lb_@AD0Ev @A
struct Ex { virtual ~Ex() __asm__("fn_00badb1c"); virtual const char* what() const throw(); };
struct Lb_@A : Ex { virtual ~Lb_@A() throw(); void operator delete(void* p) { fn_00bada68(p); } };
Lb_@A::~Lb_@A() throw() {}
