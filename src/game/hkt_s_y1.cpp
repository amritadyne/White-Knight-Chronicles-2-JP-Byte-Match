#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ex { virtual ~Ex() __asm__("fn_00badb1c"); virtual const char* what() const throw(); };
struct Lg_0102436c : Ex { Ss m_4; virtual ~Lg_0102436c() throw() {} void operator delete(void* p) { fn_00bada68(p); } };
struct Le_0102436c : Lg_0102436c { virtual ~Le_0102436c() throw(); };
Le_0102436c::~Le_0102436c() throw() {}
