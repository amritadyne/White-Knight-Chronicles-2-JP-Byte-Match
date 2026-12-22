#include "wkc2.h"

extern "C" {

typedef unsigned short E;
typedef short mask;
struct ct {
    virtual void vf0(); virtual void vf1();
    virtual bool do_is(mask, E) const;
    bool is(mask m, E c) const { return do_is(m, c); }
};
const E* fn_01027454(const ct* a0, mask m, const E* f, const E* l) {
    for (; f != l && !a0->do_is(m, *f); ++f) ;
    return f;
}

}
