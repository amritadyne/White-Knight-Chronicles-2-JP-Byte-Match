#include "wkc2.h"
#include "wkc2_xstring.h"
struct Ex { virtual ~Ex() __asm__("fn_00badb1c"); virtual const char* what() const throw(); };
struct Lg_01024194 : Ex { Ss m_4; virtual ~Lg_01024194() throw() {} void operator delete(void* p) { fn_00bada68(p); } };
struct Le_01024194 : Lg_01024194 { virtual ~Le_01024194() throw(); };
Le_01024194::~Le_01024194() throw() {}
