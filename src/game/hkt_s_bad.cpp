#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ex { virtual ~Ex() __asm__("fn_00badb1c"); virtual const char* what() const throw(); };
struct Lb_01027304 : Ex { virtual ~Lb_01027304() throw(); void operator delete(void* p) { fn_00bada68(p); } };
Lb_01027304::~Lb_01027304() throw() {}
