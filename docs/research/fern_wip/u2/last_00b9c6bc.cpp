#include "wkc2_dlmalloc.h"
extern "C" { int fn_00b9c668(mstate, mchunkptr); int fn_00b9c7a4(mstate, mchunkptr); int fn_00b9c854(mstate, mchunkptr); int fn_00b9ca30(mstate, tchunkptr); int fn_00b9cd24(mstate, mchunkptr); int fn_00b9c6bc(mstate, mchunkptr); msegmentptr fn_00b9c634(mstate, char*); }
#define A(x) if (!(x)) return 1
int f(mstate m, mchunkptr p) { msegmentptr sp = fn_00b9c634(m, (char*)p); if (sp == 0) return 1; size_t sz = chunksize(p); A((is_aligned(chunk2mem(p))) || (p->head == FENCEPOST_HEAD)); A(ok_address(m, p)); A(sz == m->topsize); A(sz > 0); A(sz == ((sp->base + sp->size) - (char*)p) - TOP_FOOT_SIZE); A(pinuse(p)); A(!next_pinuse(p)); return 0; }
// as ._Z1fP12malloc_stateP12malloc_chunk 00b9c6bc
