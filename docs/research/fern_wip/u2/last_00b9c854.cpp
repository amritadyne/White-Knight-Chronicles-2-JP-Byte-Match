#include "wkc2_dlmalloc.h"
extern "C" { int fn_00b9c668(mstate, mchunkptr); int fn_00b9c7a4(mstate, mchunkptr); int fn_00b9c854(mstate, mchunkptr); int fn_00b9ca30(mstate, tchunkptr); int fn_00b9cd24(mstate, mchunkptr); int fn_00b9c6bc(mstate, mchunkptr); msegmentptr fn_00b9c634(mstate, char*); }
#define A(x) if (!(x)) return 1
int f(mstate m, mchunkptr p) { if (fn_00b9c668(m, p)) return 1; size_t sz = p->head & ~(PINUSE_BIT|CINUSE_BIT); mchunkptr next = chunk_plus_offset(p, sz); A(!cinuse(p)); A(!next_pinuse(p)); if (p != m->dv && p != m->top) { if (sz >= MIN_CHUNK_SIZE) { A((sz & CHUNK_ALIGN_MASK) == 0); A(is_aligned(chunk2mem(p))); A(next->prev_foot == sz); A(pinuse(p)); A(next == m->top || cinuse(next)); A(p->fd->bk == p); A(p->bk->fd == p); } else A(sz == SIZE_T_SIZE); } return 0; }
// as ._Z1fP12malloc_stateP12malloc_chunk 00b9c854
