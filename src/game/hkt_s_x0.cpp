#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ex { virtual ~Ex() throw() __asm__("fn_00badb1c"); virtual const char* what() const throw(); };
struct Lg_0102423c : Ex { Ss m_4; virtual ~Lg_0102423c() throw() ; void operator delete(void* p) { fn_00bada68(p); } };
Lg_0102423c::~Lg_0102423c() throw() {}
