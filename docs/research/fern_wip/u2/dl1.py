from rr3 import *
bat.PRE='#include "wkc2_dlmalloc.h"\nextern "C" void stub_any();\n'
H='#include "wkc2_dlmalloc.h"\n'
E='extern "C" { int fn_00b9c668(mstate, mchunkptr) __attribute__((pure)); int fn_00b9c7a4(mstate, mchunkptr) __attribute__((pure)); int fn_00b9c854(mstate, mchunkptr) __attribute__((pure)); int fn_00b9ca30(mstate, tchunkptr) __attribute__((pure)); int fn_00b9cd24(mstate, mchunkptr) __attribute__((pure)); int fn_00b9c6bc(mstate, mchunkptr) __attribute__((pure)); msegmentptr fn_00b9c634(mstate, char*) __attribute__((pure)); }\n#define A(x) if (!(x)) return 1\n'
F={}
EC=E.replace('extern "C" { ','').replace(' }\n#def','\n#def')
def add(a,sy,bodies,x=''):
    F[a]=[H+E+x+b+'\n// as %s %s\n'%(sy,a) for b in bodies]
add('00b9c6bc','._Z1fP12malloc_stateP12malloc_chunk',['int f(mstate m, mchunkptr p) { msegmentptr sp = fn_00b9c634(m, (char*)p); size_t sz = chunksize(p); A(sp != 0); A((is_aligned(chunk2mem(p))) || (p->head == FENCEPOST_HEAD)); A(ok_address(m, p)); A(sz == m->topsize); A(sz > 0); A(sz == ((sp->base + sp->size) - (char*)p) - TOP_FOOT_SIZE); A(pinuse(p)); %s }'%r for r in ('A(!next_pinuse(p)); return 0;','return next_pinuse(p);','return next_pinuse(p) != 0;')])
fr='int f(mstate m, mchunkptr p) { size_t sz = p->head & ~(PINUSE_BIT|CINUSE_BIT); mchunkptr next = chunk_plus_offset(p, sz); %s A(!cinuse(p)); A(!next_pinuse(p)); if (p != m->dv && p != m->top) { if (sz >= MIN_CHUNK_SIZE) { A((sz & CHUNK_ALIGN_MASK) == 0); A(is_aligned(chunk2mem(p))); A(next->prev_foot == sz); A(pinuse(p)); A(next == m->top || cinuse(next)); A(p->fd->bk == p); A(p->bk->fd == p); } else A(sz == SIZE_T_SIZE); } return 0; }'
add('00b9c854','._Z1fP12malloc_stateP12malloc_chunk',[fr%c for c in ('if (fn_00b9c668(m, p)) return 1;','int r = fn_00b9c668(m, p); if (r) return 1;')])
ml='int f(mstate m, void* mem, size_t s) { if (mem != 0) { mchunkptr p = mem2chunk(mem); size_t sz = p->head & ~(PINUSE_BIT|CINUSE_BIT); if (fn_00b9c7a4(m, p)) return 1; A((sz & CHUNK_ALIGN_MASK) == 0); A(sz >= MIN_CHUNK_SIZE); A(sz >= s); %s } return 0; }'
add('00b9c994','._Z1fP12malloc_statePvj',[ml%c for c in ('A(sz < (s + MIN_CHUNK_SIZE));','return sz >= s + MIN_CHUNK_SIZE;','return !(sz < s + MIN_CHUNK_SIZE);','return sz < s + MIN_CHUNK_SIZE ? 0 : 1;')])
tr='''int f(mstate m, tchunkptr t) { tchunkptr head = 0; tchunkptr u = t; bindex_t tindex = t->index; size_t tsize = chunksize(t); bindex_t idx; compute_tree_index(tsize, idx); A(tindex == idx); A(tsize >= MIN_LARGE_SIZE); A(tsize >= minsize_for_tree_index(idx)); A((idx == NTREEBINS-1) || (tsize < minsize_for_tree_index((idx+1))));
 do { if (fn_00b9c668(m, ((mchunkptr)u))) return 1; A(u->index == tindex); A(chunksize(u) == tsize); A(!cinuse(u)); A(!next_pinuse(u)); A(u->fd->bk == u); A(u->bk->fd == u); if (u->parent == 0) { A(u->child[0] == 0); A(u->child[1] == 0); } else { A(head == 0); head = u; A(u->parent != u); A(u->parent->child[0] == u || u->parent->child[1] == u || *((tbinptr*)(u->parent)) == u); if (u->child[0] != 0) { A(u->child[0]->parent == u); A(u->child[0] != u); if (F(m, u->child[0])) return 1; } if (u->child[1] != 0) { A(u->child[1]->parent == u); A(u->child[1] != u); if (F(m, u->child[1])) return 1; } if (u->child[0] != 0 && u->child[1] != 0) { A(chunksize(u->child[0]) < chunksize(u->child[1])); } } u = u->fd; } while (u != t); A(head != 0); return 0; }'''
add('00b9ca30','._Z1fP12malloc_stateP17malloc_tree_chunk',[tr.replace('F(m','f(m'),tr.replace('F(m','f(m').replace('A(head != 0); return 0;','return head == 0;'),tr.replace('F(m','fn_00b9ca30(m')])
bf='''int f(mstate m, mchunkptr x) { size_t size = chunksize(x); if (is_small(size)) { bindex_t sidx = small_index(size); sbinptr b = smallbin_at(m, sidx); if (smallmap_is_marked(m, sidx)) { mchunkptr p = b; do { if (p == x) return 1; } while ((p = p->fd) != b); } } else { bindex_t tidx; compute_tree_index(size, tidx); if (treemap_is_marked(m, tidx)) { tchunkptr t = *treebin_at(m, tidx); size_t sizebits = size << leftshift_for_tree_index(tidx); while (t != 0 && chunksize(t) != size) { t = t->child[(sizebits >> (SIZE_T_BITSIZE-SIZE_T_ONE)) & 1]; sizebits <<= 1; } if (t != 0) { tchunkptr u = t; do { if (u == (tchunkptr)x) return 1; } while ((u = u->fd) != t); } } } return 0; }'''
add('00b9cd24','._Z1fP12malloc_stateP12malloc_chunk',[bf])
if __name__=='__main__':
  import sys
  for a,V in F.items():
    if len(sys.argv)>1 and a not in sys.argv: continue
    go2(a,V,['-O2'],'u2',900)
