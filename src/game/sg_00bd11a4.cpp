// Adds an item at the end of a counted list whose items know their owner.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern "C" int fn_00bd11a4(L* l, I* x) { return l->add(x); }
