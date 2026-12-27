from pad import *
z=open(S+'/dl_ffi/dl.c').read(); i,j=cut(z,'00b9d384')
hdr=z[:j]
A='#define A(x) if (!(x)) return 1;'
print('A(' in hdr)
SB='''static int chk_small(mstate m, bindex_t i) { sbinptr b = smallbin_at(m, i); mchunkptr p = b->bk; unsigned int empty = (m->smallmap & (1U << i)) == 0; if (p == b) A(empty); if (!empty) { for (; p != b; p = p->bk) { size_t size = chunksize(p); mchunkptr q; if (fn_00b9c854(m, p)) return 1; A(small_index(size) == i); A(p->bk == b || chunksize(p->bk) == chunksize(p)); q = next_chunk(p); if (q->head != FENCEPOST_HEAD) if (fn_00b9c7a4(m, q)) return 1; } } return 0; }
static int chk_tree(mstate m, bindex_t i) { tbinptr* tb = treebin_at(m, i); tchunkptr t = *tb; int empty = (m->treemap & (1U << i)) == 0; if (t == 0) A(empty); if (!empty) if (fn_00b9ca30(m, t)) return 1; return 0; }
static size_t trav(mstate m) { size_t sum = 0; if (is_initialized(m)) { msegmentptr s = &m->seg; sum += m->topsize + TOP_FOOT_SIZE; while (s != 0) { mchunkptr q = align_as_chunk(s->base); mchunkptr lastq = 0; AT(pinuse(q)); while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) { sum += chunksize(q); if (cinuse(q)) { AT(!fn_00b9cd24(m, q)); if (fn_00b9c7a4(m, q)) RT; } else { AT(q == m->dv || fn_00b9cd24(m, q)); AT(lastq == 0 || cinuse(lastq)); if (fn_00b9c854(m, q)) RT; } lastq = q; q = next_chunk(q); } s = s->next; } } return sum; }
'''
def trv(rt): return SB.replace('AT(','A2(').replace('RT;',rt+';')
CHK='''static int chk_state(mstate m) { bindex_t i; size_t total; for (i = 0; i < NSMALLBINS; ++i) if (chk_small(m, i)) return 1; for (i = 0; i < NTREEBINS; ++i) if (chk_tree(m, i)) return 1; if (m->dvsize != 0) { if (fn_00b9c668(m, m->dv)) return 1; A(m->dvsize == chunksize(m->dv)); A(m->dvsize >= MIN_CHUNK_SIZE); A(fn_00b9cd24(m, m->dv) == 0); } if (m->top != 0) { if (fn_00b9c6bc(m, m->top)) return 1; A(m->topsize == chunksize(m->top)); A(m->topsize > 0); A(fn_00b9cd24(m, m->top) == 0); } TOT A(total <= m->footprint); A(m->footprint <= m->max_footprint); return 0; }
'''
F='int fn_00b9d528(mspace msp, size_t* out) { mstate m = (mstate)msp; if (PREACTION(m)) return 0; if (chk_state(m)) return 1; { size_t maxfp = 0, fp = 0, used = 0; if (is_initialized(m)) { maxfp = m->max_footprint; fp = m->footprint; INUSE(m, used) } fn_00b9d070(m, 0, (size_t)-1, 3, 0); if (out != 0) { out[0] = maxfp; out[1] = fp; out[2] = used; } } return 0; }\n'
T1='static int trav2(mstate m, size_t* r);\n'
V=[];N=[]
SB1=SB.replace('static size_t trav(mstate m)','static int trav(mstate m, size_t* r)').replace('return sum; }','*r = sum; return 0; }').replace('AT(','A(').replace('RT;','return 1;')
SB2=SB.replace('AT(','A2(').replace('RT;','return (size_t)-1;')
V.append(hdr+SB1+CHK.replace('TOT','if (trav(m, &total)) return 1;')+F); N.append('ptr')
V.append(hdr+'#define A2(x) if (!(x)) return (size_t)-1;\n'+SB2+CHK.replace('TOT','total = trav(m);')+F); N.append('-1')
open(S+'/dl_ffi/dl_s.c','w').write(V[0])
