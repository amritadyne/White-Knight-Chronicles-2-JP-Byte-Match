/* The allocator: dlmalloc 2.8.3 by Doug Lea, which its author released to the public domain
   (http://creativecommons.org/licenses/publicdomain), with the changes of this build: the check functions
   return 1 on failure, every call ends in a trace record, and more memory comes from the system.

   Included by src/game/dlmalloc.c and src/game/dlmalloc_malloc.c. GCC 4.1 visits variables in the order of
   their declaration numbers, so in the big functions the number of declarations in the whole file decides
   registers and block order. The original included headers we don't have; each source stands in for them
   with as many unused declarations as its functions need. */
#include "wkc2_dlmalloc.h"
typedef unsigned int u32;
typedef unsigned long long u64;
typedef long long s64;
#define NI __attribute__((noinline))
#define A(x)                                                                                                 \
    if (!(x)) return 1
struct malloc_params {
    size_t magic, page_size, granularity, mmap_threshold, trim_threshold;
    flag_t default_mflags;
    u64 pos;
    mstate gm;
    size_t limit;
};
/* Shared by all spaces. Static, as in the original: no pointer can reach it, so its members stay in
 * registers. */
static struct malloc_params g_015526d0_;
#define mparams g_015526d0_
extern size_t g_0141e320_[2];
#define g_page_ g_0141e320_[0]
extern int g_011bf108_[];
int sys_lwmutex_create(void *, void *);
int sys_lwmutex_lock(void *, u64);
int sys_lwmutex_unlock(void *);
void fn_00b9abf4(const char *, const char *);
#undef assert
/* The messages name the line of Sony's malloc_lv2.c: each #line below gives the one that the statement after it had there. */
#define ASSERT_TEXT(line, x) "/home/kanee/svnwork/ps3-svn/svn/sys/trunk/dinkumware/dinkum-pu/source/sys/lv2/malloc_lv2.c:" #line " " x
#define ASSERT_AT(line, x) ASSERT_TEXT(line, x)
#define assert(x) ((x) ? (void)0 : fn_00b9abf4(ASSERT_AT(__LINE__, #x), __func__))
void mspace_free(void *, void *) __asm__("fn_00b9dac4");
/* --- Checks: 1 on failure --- */
msegmentptr fn_00b9c634(mstate m, char *addr) {
    msegmentptr sp = &m->seg;
    for (;;) {
        if (addr >= sp->base && addr < sp->base + sp->size) return sp;
        if ((sp = sp->next) == 0) return 0;
    }
}

#define segment_holding fn_00b9c634
int fn_00b9c668(mstate m, mchunkptr p) {
    A((is_aligned(chunk2mem(p))) || (p->head == FENCEPOST_HEAD));
    A(ok_address(m, p));
    return 0;
}

int fn_00b9c6bc(mstate m, mchunkptr p) {
    msegmentptr sp = fn_00b9c634(m, (char *)p);
    size_t sz = chunksize(p);
    A(sp != 0);
    A((is_aligned(chunk2mem(p))) || (p->head == FENCEPOST_HEAD));
    A(ok_address(m, p));
    A(sz == m->topsize);
    A(sz > 0);
    A(sz == ((sp->base + sp->size) - (char *)p) - TOP_FOOT_SIZE);
    A(pinuse(p));
    A(!next_pinuse(p));
    return 0;
}

int fn_00b9c7a4(mstate m, mchunkptr p) {
    if (fn_00b9c668(m, p)) return 1;
    A(cinuse(p));
    A(next_pinuse(p));
    A(pinuse(p) || next_chunk(prev_chunk(p)) == p);
    return 0;
}

int fn_00b9c854(mstate m, mchunkptr p) {
    size_t sz = p->head & ~(PINUSE_BIT | CINUSE_BIT);
    mchunkptr next = chunk_plus_offset(p, sz);
    if (fn_00b9c668(m, p)) return 1;
    A(!cinuse(p));
    A(!next_pinuse(p));
    if (p != m->dv && p != m->top) {
        if (sz >= MIN_CHUNK_SIZE) {
            A((sz & CHUNK_ALIGN_MASK) == 0);
            A(is_aligned(chunk2mem(p)));
            A(next->prev_foot == sz);
            A(pinuse(p));
            A(next == m->top || cinuse(next));
            A(p->fd->bk == p);
            A(p->bk->fd == p);
        } else
            A(sz == SIZE_T_SIZE);
    }
    return 0;
}

int fn_00b9c994(mstate m, void *mem, size_t s) {
    if (mem != 0) {
        mchunkptr p = mem2chunk(mem);
        size_t sz = p->head & ~(PINUSE_BIT | CINUSE_BIT);
        if (fn_00b9c7a4(m, p)) return 1;
        A((sz & CHUNK_ALIGN_MASK) == 0);
        A(sz >= MIN_CHUNK_SIZE);
        A(sz >= s);
        A(sz < (s + MIN_CHUNK_SIZE));
    }
    return 0;
}

int fn_00b9ca30(mstate m, tchunkptr t) {
    tchunkptr head = 0;
    tchunkptr u = t;
    bindex_t tindex = t->index;
    size_t tsize = chunksize(t);
    bindex_t idx;
    compute_tree_index(tsize, idx);
    A(tindex == idx);
    A(tsize >= MIN_LARGE_SIZE);
    A(tsize >= minsize_for_tree_index(idx));
    A((idx == NTREEBINS - 1) || (tsize < minsize_for_tree_index((idx + 1))));
    do {
        if (fn_00b9c668(m, ((mchunkptr)u))) return 1;
        A(u->index == tindex);
        A(chunksize(u) == tsize);
        A(!cinuse(u));
        A(!next_pinuse(u));
        A(u->fd->bk == u);
        A(u->bk->fd == u);
        if (u->parent == 0) {
            A(u->child[0] == 0);
            A(u->child[1] == 0);
        } else {
            A(head == 0);
            head = u;
            A(u->parent != u);
            A(u->parent->child[0] == u || u->parent->child[1] == u || *((tbinptr *)(u->parent)) == u);
            if (u->child[0] != 0) {
                A(u->child[0]->parent == u);
                A(u->child[0] != u);
                if (fn_00b9ca30(m, u->child[0])) return 1;
            }
            if (u->child[1] != 0) {
                A(u->child[1]->parent == u);
                A(u->child[1] != u);
                if (fn_00b9ca30(m, u->child[1])) return 1;
            }
            if (u->child[0] != 0 && u->child[1] != 0) {
                A(chunksize(u->child[0]) < chunksize(u->child[1]));
            }
        }
        u = u->fd;
    } while (u != t);
    A(head != 0);
    return 0;
}

int fn_00b9cd24(mstate m, mchunkptr x) {
    size_t size = chunksize(x);
    if (is_small(size)) {
        bindex_t sidx = small_index(size);
        sbinptr b = smallbin_at(m, sidx);
        if (smallmap_is_marked(m, sidx)) {
            mchunkptr p = b;
            do {
                if (p == x) return 1;
            } while ((p = p->fd) != b);
        }
    } else {
        bindex_t tidx;
        compute_tree_index(size, tidx);
        if (treemap_is_marked(m, tidx)) {
            tchunkptr t = *treebin_at(m, tidx);
            size_t sizebits = size << leftshift_for_tree_index(tidx);
            while (t != 0 && chunksize(t) != size) {
                t = t->child[(sizebits >> (SIZE_T_BITSIZE - SIZE_T_ONE)) & 1];
                sizebits <<= 1;
            }
            if (t != 0) {
                tchunkptr u = t;
                do {
                    if (u == (tchunkptr)x) return 1;
                } while ((u = u->fd) != t);
            }
        }
    }
    return 0;
}

#undef check_free_chunk
#undef check_inuse_chunk
#undef check_malloced_chunk
#undef check_top_chunk
#define check_free_chunk(M, P) fn_00b9c854(M, P)
#define check_inuse_chunk(M, P) fn_00b9c7a4(M, P)
#define check_malloced_chunk(M, P, N) fn_00b9c994(M, P, N)
#define check_top_chunk(M, P) fn_00b9c6bc(M, P)
#define init_top fn_00b9ceec
#define init_bins fn_00b9cf50
void init_top(mstate, mchunkptr, size_t) NI;
void init_bins(mstate) NI;
void init_top(mstate m, mchunkptr p, size_t psize) {
    size_t offset = align_offset(chunk2mem(p));
    p = (mchunkptr)((char *)p + offset);
    psize -= offset;
    m->top = p;
    m->topsize = psize;
    p->head = psize | PINUSE_BIT;
    chunk_plus_offset(p, psize)->head = TOP_FOOT_SIZE;
    m->trim_check = mparams.trim_threshold;
}

void init_bins(mstate m) {
    bindex_t i;
    for (i = 0; i < NSMALLBINS; ++i) {
        sbinptr bin = smallbin_at(m, i);
        bin->fd = bin->bk = bin;
    }
}

void fn_00b9cfbc(void) NI;
/* --- Set-up and locking --- */
void fn_00b9cfbc(void) {
    if (mparams.page_size == 0) {
        size_t s = g_page_;
        mparams.default_mflags = USE_LOCK_BIT | USE_MMAP_BIT | USE_NONCONTIGUOUS_BIT;
        mparams.magic = (size_t)0x58585858U;
        mparams.mmap_threshold = s;
        mparams.trim_threshold = s - 1;
        mparams.page_size = s;
        mparams.granularity = s;
        if ((s & (s - 1)) != 0) ABORT;
    }
}

#define init_mparams fn_00b9cfbc
int fn_00b9d02c(mstate m) NI;
int fn_00b9d02c(mstate m) {
    if (sys_lwmutex_lock(&m->mutex, 0)) ABORT;
    return 0;
}

#define PREACTION(M) fn_00b9d02c(M)

typedef void *mspace;
#define INUSE(m, used)                                                                                       \
    {                                                                                                        \
        msegmentptr s = &m->seg;                                                                             \
        used = m->footprint - (m->topsize + TOP_FOOT_SIZE);                                                  \
        while (s != 0) {                                                                                     \
            mchunkptr q = align_as_chunk(s->base);                                                           \
            while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) {                        \
                if (!cinuse(q)) used -= chunksize(q);                                                        \
                q = next_chunk(q);                                                                           \
            }                                                                                                \
            s = s->next;                                                                                     \
        }                                                                                                    \
    }
/* System calls, with every argument register as an output (the shape of the SDK's macros). */
static inline int sc403(int n, u64 a1, u64 a2, u64 a3, u64 a4) {
    register u64 p1 __asm__("3") = a1;
    register u64 p2 __asm__("4") = a2;
    register u64 p3 __asm__("5") = a3;
    register u64 p4 __asm__("6") = a4;
    register u64 p5 __asm__("7");
    register u64 p6 __asm__("8");
    register u64 p7 __asm__("9");
    register u64 p8 __asm__("10");
    register u64 p11 __asm__("11") = n;
    __asm__ volatile("sc"
                     : "=r"(p11), "=r"(p1), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7),
                       "=r"(p8)
                     : "r"(p11), "r"(p1), "r"(p2), "r"(p3), "r"(p4)
                     : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory");
    return p1;
}

static inline int sc352(int n, u64 a1) {
    register u64 p1 __asm__("3") = a1;
    register u64 p2 __asm__("4");
    register u64 p3 __asm__("5");
    register u64 p4 __asm__("6");
    register u64 p5 __asm__("7");
    register u64 p6 __asm__("8");
    register u64 p7 __asm__("9");
    register u64 p8 __asm__("10");
    register u64 p11 __asm__("11") = n;
    __asm__ volatile("sc"
                     : "=r"(p11), "=r"(p1), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7),
                       "=r"(p8)
                     : "r"(p11), "r"(p1)
                     : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory");
    return p1;
}

extern u32 g_011bf428_;
struct meminfo {
    u32 total, avail;
};
/* Sets the space that malloc grows through system calls, and warns when little memory is left. */
void fn_00ba0d44(void *m) {
    {
        mstate g = mparams.gm;
        int r;
        if (g == 0) mparams.gm = g = (mstate)m;
        r = sys_lwmutex_create(&g->mutex, g_011bf108_);
        if (r) ABORT;
        g_0141e320_[0] = g_0141e320_[1];
        {
            struct meminfo mi;
            u32 lim;
            sc352(352, (u32)&mi);
            lim = g_011bf428_;
            if ((mi.avail >> 20) < lim) {
                char buf[] = "WARNING : `_malloc_limit' is ignored (maybe too large).\n";
                unsigned n;
                sc403(403, 1, (u32)buf, 57, (u32)&n);
                mparams.limit = r;
            } else
                mparams.limit = lim << 20;
        }
    }
}

struct trace_head {
    u64 size, unk8, enabled, wrap, used;
};
extern struct trace_head *g_0157f5c8_;
extern char *g_0157f5cc_;
int sys_ppu_thread_get_id(u64 *);
/* Appends a record of one call, with the stack, to the trace buffer. */
void fn_00b9d070(mstate a, size_t bytes, size_t mem, int op, size_t old) {
    mstate m = a;
    u64 id, tb;
    u32 sp;
    size_t used = 0, foot = 0;
    u32 *p;
    u64 *fp;
    if (g_0157f5c8_ != 0 && g_0157f5cc_ != 0 && g_0157f5c8_->enabled != 0) {
        if (mparams.pos + 32 >= g_0157f5c8_->size) {
            if (g_0157f5c8_->wrap == 0) goto out;
            mparams.pos = 0;
        }
        __asm__ volatile("mftb %0" : "=r"(tb));
        sys_ppu_thread_get_id(&id);
        if (is_initialized(m)) {
            msegmentptr s = &m->seg;
            used = m->footprint;
            foot = used - (m->topsize + TOP_FOOT_SIZE);
            while (s != 0) {
                mchunkptr q = align_as_chunk(s->base);
                while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) {
                    if (!cinuse(q)) foot -= chunksize(q);
                    q = next_chunk(q);
                }
                s = s->next;
            }
        }
        p = (u32 *)(g_0157f5cc_ + mparams.pos);
        mparams.pos += 32;
        *p++ = tb;
        *p++ = id;
        *p++ = op;
        *p++ = old;
        *p++ = bytes;
        *p++ = mem;
        *p++ = used;
        *p++ = foot;
        __asm__ volatile("mr %0,1" : "=r"(sp));
        fp = (u64 *)(u32) * (u64 *)sp;
        while (fp != 0) {
            if (mparams.pos + 8 > g_0157f5c8_->size) break;
            mparams.pos += 4;
            *p++ = (u32)fp[2];
            fp = (u64 *)(u32)fp[0];
        }
        *p = 0;
        mparams.pos += 4;
        g_0157f5c8_->used = mparams.pos;
    }
out:
    if (sys_lwmutex_unlock(&m->mutex)) ABORT;
}

int fn_00b9d384(mspace msp) {
    mstate m = (mstate)msp;
    size_t used;
    if (PREACTION(m)) return 1;
    if (!is_initialized(m)) {
        fn_00b9d070(m, 0, (size_t)-1, 3, 0);
        return 1;
    }
    INUSE(m, used) fn_00b9d070(m, 0, (size_t)-1, 3, 0);
    if ((mstate)(int)m == mparams.gm) return used < 16;
    return used < 512;
}

/* --- Whole-space checks --- */
static int chk_small(mstate m, bindex_t i) {
    sbinptr b = smallbin_at(m, i);
    mchunkptr p = b->bk;
    unsigned int empty = (m->smallmap & (1U << i)) == 0;
    if (p == b) A(empty);
    if (!empty) {
        for (; p != b; p = p->bk) {
            size_t size = chunksize(p);
            mchunkptr q;
            if (fn_00b9c854(m, p)) return 1;
            A(small_index(size) == i);
            A(p->bk == b || chunksize(p->bk) == chunksize(p));
            q = next_chunk(p);
            if (q->head != FENCEPOST_HEAD)
                if (fn_00b9c7a4(m, q)) return 1;
        }
    }
    return 0;
}

static int chk_tree(mstate m, bindex_t i) {
    tbinptr *tb = treebin_at(m, i);
    tchunkptr t = *tb;
    int empty = (m->treemap & (1U << i)) == 0;
    if (t == 0) A(empty);
    if (!empty)
        if (fn_00b9ca30(m, t)) return 1;
    return 0;
}

static int trav(mstate m, size_t *r) {
    size_t sum = *r;
    if (is_initialized(m)) {
        msegmentptr s = &m->seg;
        sum += m->topsize + TOP_FOOT_SIZE;
        while (s != 0) {
            mchunkptr q = align_as_chunk(s->base);
            mchunkptr lastq = 0;
            A(pinuse(q));
            while (segment_holds(s, q) && q != m->top && q->head != FENCEPOST_HEAD) {
                sum += chunksize(q);
                if (cinuse(q)) {
                    A(!fn_00b9cd24(m, q));
                    if (fn_00b9c7a4(m, q)) return 1;
                } else {
                    A(q == m->dv || fn_00b9cd24(m, q));
                    A(lastq == 0 || cinuse(lastq));
                    if (fn_00b9c854(m, q)) return 1;
                }
                lastq = q;
                q = next_chunk(q);
            }
            s = s->next;
        }
    }
    *r = sum;
    return 0;
}

static int chk_state(mstate m) {
    bindex_t i;
    size_t total;
    for (i = 0; i < NSMALLBINS; ++i)
        if (chk_small(m, i)) return 1;
    for (i = 0; i < NTREEBINS; ++i)
        if (chk_tree(m, i)) return 1;
    if (m->dvsize != 0) {
        if (fn_00b9c668(m, m->dv)) return 1;
        A(m->dvsize == chunksize(m->dv));
        A(m->dvsize >= MIN_CHUNK_SIZE);
        A(fn_00b9cd24(m, m->dv) == 0);
    }
    if (m->top != 0) {
        if (fn_00b9c6bc(m, m->top)) return 1;
        A(m->topsize == chunksize(m->top));
        A(m->topsize > 0);
        A(fn_00b9cd24(m, m->top) == 0);
    }
    total = 0;
    if (trav(m, &total)) return 1;
    A(total <= m->footprint);
    return m->footprint > m->max_footprint;
}

int fn_00b9d528(mspace msp, size_t *out) {
    mstate m = (mstate)msp;
    if (PREACTION(m)) return 0;
    if (chk_state(m)) return 1;
    {
        size_t maxfp = 0, fp = 0, used = 0;
        if (is_initialized(m)) {
            maxfp = m->max_footprint;
            fp = m->footprint;
            INUSE(m, used)
        }
        fn_00b9d070(m, 0, (size_t)-1, 3, 0);
        if (out != 0) {
            out[0] = maxfp;
            out[1] = fp;
            out[2] = used;
        }
    }
    return 0;
}

static int has_segment_link(mstate m, msegmentptr ss) {
    msegmentptr sp = &m->seg;
    for (;;) {
        if ((char *)sp >= ss->base && (char *)sp < ss->base + ss->size) return 1;
        if ((sp = sp->next) == 0) return 0;
    }
}

#define CALL_MREMAP(a, o, n, mv) MFAIL
#define CALL_MUNMAP(a, s) (-1)
#define MFAIL ((void *)(MAX_SIZE_T))
#define CMFAIL ((char *)(MFAIL))
#define should_trim(M, s) ((s) > (M)->trim_check)
#undef is_mmapped
#define is_mmapped(p) 0
#undef USE_MMAP_BIT
#define USE_MMAP_BIT 1
/* --- Allocation --- */
static size_t release_unused_segments(mstate m) {
    size_t released = 0;
    msegmentptr pred = 0;
    msegmentptr sp = m->seg.next;
    while (sp != 0) {
        char *base = sp->base;
        size_t size = sp->size;
        msegmentptr next = sp->next;
        if (is_mmapped_segment(sp)) {
            mchunkptr p = align_as_chunk(base);
            size_t psize = chunksize(p);
            if (!cinuse(p) && p != m->top && segment_holds(sp, pred) &&
                (char *)p + psize >= base + size - TOP_FOOT_SIZE) {
                tchunkptr tp = (tchunkptr)p;

                if (p == m->dv) {
                    m->dv = 0;
                    m->dvsize = 0;
                } else {
                    unlink_large_chunk(m, tp);
                }
                if (CALL_MUNMAP(base, size) == 0) {
                    released += size;
                    m->footprint -= size;
                    sp = pred;
                    sp->next = next;
                } else {
                    insert_large_chunk(m, tp, psize);
                }
            }
        }
        pred = sp;
        sp = next;
    }
    return released;
}

static int sys_trim(mstate m, size_t pad) {
    size_t released = 0;
    if (pad < MAX_REQUEST && is_initialized(m)) {
        pad += TOP_FOOT_SIZE;
        if (m->topsize > pad) {
            size_t unit = mparams.granularity;
            size_t extra = ((m->topsize - pad + (unit - SIZE_T_ONE)) / unit - SIZE_T_ONE) * unit;
            msegmentptr sp = segment_holding(m, (char *)m->top);
            {
                if (is_mmapped_segment(sp)) {
                    if (HAVE_MMAP && sp->size >= extra && !has_segment_link(m, sp)) {
                        size_t newsize = sp->size - extra;
                        if ((CALL_MREMAP(sp->base, sp->size, newsize, 0) != MFAIL) ||
                            (CALL_MUNMAP(sp->base + newsize, extra) == 0)) {
                            released = extra;
                        }
                    }
                } else if (HAVE_MORECORE) {
                    if (extra >= HALF_MAX_SIZE_T) extra = (HALF_MAX_SIZE_T) + SIZE_T_ONE - unit;

                    {
                        char *old_br = (char *)((size_t)(0));
                        if (old_br == sp->base + sp->size) {
                            char *rel_br = (char *)((size_t)(-extra));
                            char *new_br = (char *)((size_t)(0));
                            if (rel_br != CMFAIL && new_br < old_br) released = old_br - new_br;
                        }
                    }
                }
            }
            if (released != 0) {
                sp->size -= released;
                m->footprint -= released;
                init_top(m, m->top, m->topsize - released);
                check_top_chunk(m, m->top);
            }
        }
        if (use_noncontiguous(m)) released += release_unused_segments(m);
        if (released == 0) m->trim_check = MAX_SIZE_T;
    }
    return (released != 0) ? 1 : 0;
}

#undef internal_malloc
#define internal_malloc fn_00b9e8e8
#undef internal_free
#define internal_free mspace_free
#undef CORRUPTION_ERROR_ACTION
#define CORRUPTION_ERROR_ACTION(m) abort()
void internal_free(mspace, void *);
void *internal_malloc(mspace, size_t);
static void *prepend_alloc(mstate m, char *newbase, char *oldbase, size_t nb) {
    mchunkptr p = align_as_chunk(newbase);
    mchunkptr oldfirst = align_as_chunk(oldbase);
    size_t psize = (char *)oldfirst - (char *)p;
    mchunkptr q = chunk_plus_offset(p, nb);
    size_t qsize = psize - nb;
    set_size_and_pinuse_of_inuse_chunk(m, p, nb);
    assert((char *)oldfirst > (char *)q);
    assert(pinuse(oldfirst));
    assert(qsize >= MIN_CHUNK_SIZE);
    if (oldfirst == m->top) {
        size_t tsize = m->topsize += qsize;
        m->top = q;
        q->head = tsize | PINUSE_BIT;
        check_top_chunk(m, q);
    } else if (oldfirst == m->dv) {
        size_t dsize = m->dvsize += qsize;
        m->dv = q;
        set_size_and_pinuse_of_free_chunk(q, dsize);
    } else {
        if (!cinuse(oldfirst)) {
            size_t nsize = chunksize(oldfirst);
            unlink_chunk(m, oldfirst, nsize);
            oldfirst = chunk_plus_offset(oldfirst, nsize);
            qsize += nsize;
        }
        set_free_with_pinuse(q, qsize, oldfirst);
        insert_chunk(m, q, qsize);
        check_free_chunk(m, q);
    }
    check_malloced_chunk(m, chunk2mem(p), nb);
    return chunk2mem(p);
}

static void add_segment(mstate m, char *tbase, size_t tsize, flag_t mmapped) {
    char *old_top = (char *)m->top;
    msegmentptr oldsp = segment_holding(m, old_top);
    char *old_end = oldsp->base + oldsp->size;
    size_t ssize = pad_request(sizeof(struct malloc_segment));
    char *rawsp = old_end - (ssize + FOUR_SIZE_T_SIZES + CHUNK_ALIGN_MASK);
    size_t offset = align_offset(chunk2mem(rawsp));
    char *asp = rawsp + offset;
    char *csp = (asp < (old_top + MIN_CHUNK_SIZE)) ? old_top : asp;
    mchunkptr sp = (mchunkptr)csp;
    msegmentptr ss = (msegmentptr)(chunk2mem(sp));
    mchunkptr tnext = chunk_plus_offset(sp, ssize);
    mchunkptr p = tnext;
    int nfences = 0;
    init_top(m, (mchunkptr)tbase, tsize - TOP_FOOT_SIZE);
    assert(is_aligned(ss));
    set_size_and_pinuse_of_inuse_chunk(m, sp, ssize);
    ss->base = tbase;
    ss->size = tsize;
    (void)set_segment_flags(ss, mmapped);
    ss->next = m->seg.next;
    m->seg.next = ss;
    for (;;) {
        mchunkptr nextp = chunk_plus_offset(p, SIZE_T_SIZE);
        p->head = FENCEPOST_HEAD;
        ++nfences;
        if ((char *)(&(nextp->head)) < old_end)
            p = nextp;
        else
            break;
    }
    assert(nfences >= 2);
    if (csp != old_top) {
        mchunkptr q = (mchunkptr)old_top;
        size_t psize = csp - old_top;
        mchunkptr tn = chunk_plus_offset(q, psize);
        set_free_with_pinuse(q, psize, tn);
        insert_chunk(m, q, psize);
    }
    check_top_chunk(m, m->top);
}

static inline int sys_348(u64 a1, u64 a2, u64 a3) {
    register u64 p1 __asm__("3") = a1;
    register u64 p2 __asm__("4") = a2;
    register u64 p3 __asm__("5") = a3;
    register u64 p4 __asm__("6");
    register u64 p5 __asm__("7");
    register u64 p6 __asm__("8");
    register u64 p7 __asm__("9");
    register u64 p8 __asm__("10");
    register u64 p11 __asm__("11") = 348;
    __asm__ volatile("sc"
                     : "=r"(p11), "=r"(p1), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7),
                       "=r"(p8)
                     : "r"(p11), "r"(p1), "r"(p2), "r"(p3)
                     : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory");
    return p1;
}

static char *call_mmap(mstate m, size_t asize) {
    unsigned addr;
    if ((mparams.limit != 0 && m->max_footprint + asize > mparams.limit) ||
        sys_348(asize, g_page_ == 0x100000 ? 1024 : 512, (u32)&addr) != 0)
        addr = -1;
    return (char *)addr;
}

static void *sys_alloc(mstate m, size_t nb) {
    char *tbase = CMFAIL;
    size_t tsize = 0;
    flag_t mmap_flag = IS_MMAPPED_BIT;
    if ((mstate)(int)m == mparams.gm) {
        init_mparams();
        {
            size_t asize = granularity_align(nb + TOP_FOOT_SIZE + SIZE_T_ONE);
            if (asize > nb) {
                char *mp = call_mmap(m, asize);
                if (mp != CMFAIL) {
                    tbase = mp;
                    tsize = asize;
                }
            }
        }
    }
    if (tbase != CMFAIL) {
        if ((m->footprint += tsize) > m->max_footprint) m->max_footprint = m->footprint;
        if (!is_initialized(m)) {
            m->seg.base = m->least_addr = tbase;
            m->seg.size = tsize;
            (void)set_segment_flags(&m->seg, mmap_flag);
            m->magic = mparams.magic;
            m->mflags = mparams.default_mflags;
            init_bins(m);
            if ((mstate)(int)m == mparams.gm)
                init_top(m, (mchunkptr)tbase, tsize - TOP_FOOT_SIZE);
            else {
                mchunkptr mn = next_chunk(mem2chunk(m));
                init_top(m, mn, (size_t)((tbase + tsize) - (char *)mn) - TOP_FOOT_SIZE);
            }
        } else {
            msegmentptr sp = &m->seg;
            while (sp != 0 && tbase != sp->base + sp->size)
                sp = sp->next;
            if (sp != 0 && 1 && (get_segment_flags(sp) & IS_MMAPPED_BIT) == mmap_flag &&
                segment_holds(sp, m->top)) {
                sp->size += tsize;
                init_top(m, m->top, m->topsize + tsize);
            } else {
                if (tbase < m->least_addr) m->least_addr = tbase;
                sp = &m->seg;
                while (sp != 0 && sp->base != tbase + tsize)
                    sp = sp->next;
                if (sp != 0 && 1 && (get_segment_flags(sp) & IS_MMAPPED_BIT) == mmap_flag) {
                    char *oldbase = sp->base;
                    sp->base = tbase;
                    sp->size += tsize;
                    return prepend_alloc(m, tbase, oldbase, nb);
                } else
                    add_segment(m, tbase, tsize, mmap_flag);
            }
        }
        if (nb < m->topsize) {
            size_t rsize = m->topsize -= nb;
            mchunkptr p = m->top;
            mchunkptr r = m->top = chunk_plus_offset(p, nb);
            r->head = rsize | PINUSE_BIT;
            set_size_and_pinuse_of_inuse_chunk(m, p, nb);
            check_top_chunk(m, m->top);
            check_malloced_chunk(m, chunk2mem(p), nb);
            return chunk2mem(p);
        }
    }
    return 0;
}

static void *tmalloc_large(mstate m, size_t nb) {
    tchunkptr v = 0;
    size_t rsize = -nb;
    tchunkptr t;
    bindex_t idx;
    compute_tree_index(nb, idx);
    if ((t = *treebin_at(m, idx)) != 0) {
        size_t sizebits = nb << leftshift_for_tree_index(idx);
        tchunkptr rst = 0;
        for (;;) {
            tchunkptr rt;
            size_t trem = chunksize(t) - nb;
            if (trem < rsize) {
                v = t;
                if ((rsize = trem) == 0) break;
            }
            rt = t->child[1];
            t = t->child[(sizebits >> (SIZE_T_BITSIZE - SIZE_T_ONE)) & 1];
            if (rt != 0 && rt != t) rst = rt;
            if (t == 0) {
                t = rst;
                break;
            }
            sizebits <<= 1;
        }
    }
    if (t == 0 && v == 0) {
        binmap_t leftbits = left_bits(idx2bit(idx)) & m->treemap;
        if (leftbits != 0) {
            bindex_t i;
            binmap_t leastbit = least_bit(leftbits);
            compute_bit2idx(leastbit, i);
            t = *treebin_at(m, i);
        }
    }
    while (t != 0) {
        size_t trem = chunksize(t) - nb;
        if (trem < rsize) {
            rsize = trem;
            v = t;
        }
        t = leftmost_child(t);
    }
    if (v != 0 && rsize < (size_t)(m->dvsize - nb)) {
        if (RTCHECK(ok_address(m, v))) {
            mchunkptr r = chunk_plus_offset(v, nb);
            assert(chunksize(v) == rsize + nb);
            if (RTCHECK(ok_next(v, r))) {
                unlink_large_chunk(m, v);
                if (rsize < MIN_CHUNK_SIZE)
                    set_inuse_and_pinuse(m, v, (rsize + nb));
                else {
                    set_size_and_pinuse_of_inuse_chunk(m, v, nb);
                    set_size_and_pinuse_of_free_chunk(r, rsize);
                    insert_chunk(m, r, rsize);
                }
                return chunk2mem(v);
            }
        }
        CORRUPTION_ERROR_ACTION(m);
    }
    return 0;
}

static void *tmalloc_small(mstate m, size_t nb) {
    tchunkptr t, v;
    size_t rsize;
    bindex_t i;
    binmap_t leastbit = least_bit(m->treemap);
    compute_bit2idx(leastbit, i);
    v = t = *treebin_at(m, i);
    rsize = chunksize(t) - nb;
    while ((t = leftmost_child(t)) != 0) {
        size_t trem = chunksize(t) - nb;
        if (trem < rsize) {
            rsize = trem;
            v = t;
        }
    }
    if (RTCHECK(ok_address(m, v))) {
        mchunkptr r = chunk_plus_offset(v, nb);
        assert(chunksize(v) == rsize + nb);
        if (RTCHECK(ok_next(v, r))) {
            unlink_large_chunk(m, v);
            if (rsize < MIN_CHUNK_SIZE)
                set_inuse_and_pinuse(m, v, (rsize + nb));
            else {
                set_size_and_pinuse_of_inuse_chunk(m, v, nb);
                set_size_and_pinuse_of_free_chunk(r, rsize);
                replace_dv(m, r, rsize);
            }
            return chunk2mem(v);
        }
    }
    CORRUPTION_ERROR_ACTION(m);
    return 0;
}

#define POSTACTION(M) fn_00b9d070(M, bytes, (size_t)mem, 1, (size_t)0)
void *fn_00b9e8e8(mspace msp, size_t bytes) {
    mstate ms = (mstate)msp;
    if (0) {
        USAGE_ERROR_ACTION(ms, ms);
        return 0;
    }
    if (!PREACTION(ms)) {
        void *mem;
        size_t nb;
        if (bytes <= MAX_SMALL_REQUEST) {
            bindex_t idx;
            binmap_t smallbits;
            nb = (bytes < MIN_REQUEST) ? MIN_CHUNK_SIZE : pad_request(bytes);
            idx = small_index(nb);
            smallbits = ms->smallmap >> idx;
            if ((smallbits & 0x3U) != 0) {
                mchunkptr b, p;
                idx += ~smallbits & 1;
                b = smallbin_at(ms, idx);
                p = b->fd;
                assert(chunksize(p) == small_index2size(idx));
                unlink_first_small_chunk(ms, b, p, idx);
                set_inuse_and_pinuse(ms, p, small_index2size(idx));
                mem = chunk2mem(p);
                check_malloced_chunk(ms, mem, nb);
                goto postaction;
            } else if (nb > ms->dvsize) {
                if (smallbits != 0) {
                    mchunkptr b, p, r;
                    size_t rsize;
                    bindex_t i;
                    binmap_t leftbits = (smallbits << idx) & left_bits(idx2bit(idx));
                    binmap_t leastbit = least_bit(leftbits);
                    compute_bit2idx(leastbit, i);
                    b = smallbin_at(ms, i);
                    p = b->fd;
                    assert(chunksize(p) == small_index2size(i));
                    unlink_first_small_chunk(ms, b, p, i);
                    rsize = small_index2size(i) - nb;
                    if (SIZE_T_SIZE != 4 && rsize < MIN_CHUNK_SIZE)
                        set_inuse_and_pinuse(ms, p, small_index2size(i));
                    else {
                        set_size_and_pinuse_of_inuse_chunk(ms, p, nb);
                        r = chunk_plus_offset(p, nb);
                        set_size_and_pinuse_of_free_chunk(r, rsize);
                        replace_dv(ms, r, rsize);
                    }
                    mem = chunk2mem(p);
                    check_malloced_chunk(ms, mem, nb);
                    goto postaction;
                } else if (ms->treemap != 0 && (mem = tmalloc_small(ms, nb)) != 0) {
                    check_malloced_chunk(ms, mem, nb);
                    goto postaction;
                }
            }
        } else if (bytes >= MAX_REQUEST)
            nb = MAX_SIZE_T;
        else {
            nb = pad_request(bytes);
            if (ms->treemap != 0 && (mem = tmalloc_large(ms, nb)) != 0) {
                check_malloced_chunk(ms, mem, nb);
                goto postaction;
            }
        }
        if (nb <= ms->dvsize) {
            size_t rsize = ms->dvsize - nb;
            mchunkptr p = ms->dv;
            if (rsize >= MIN_CHUNK_SIZE) {
                mchunkptr r = ms->dv = chunk_plus_offset(p, nb);
                ms->dvsize = rsize;
                set_size_and_pinuse_of_free_chunk(r, rsize);
                set_size_and_pinuse_of_inuse_chunk(ms, p, nb);
            } else {
                size_t dvs = ms->dvsize;
                ms->dvsize = 0;
                ms->dv = 0;
                set_inuse_and_pinuse(ms, p, dvs);
            }
            mem = chunk2mem(p);
            check_malloced_chunk(ms, mem, nb);
            goto postaction;
        } else if (nb < ms->topsize) {
            size_t rsize = ms->topsize -= nb;
            mchunkptr p = ms->top;
            mchunkptr r = ms->top = chunk_plus_offset(p, nb);
            r->head = rsize | PINUSE_BIT;
            set_size_and_pinuse_of_inuse_chunk(ms, p, nb);
            mem = chunk2mem(p);
            check_top_chunk(ms, ms->top);
            check_malloced_chunk(ms, mem, nb);
            goto postaction;
        }
        mem = sys_alloc(ms, nb);
    postaction:
        POSTACTION(ms);
        return mem;
    }
    return 0;
}

#undef POSTACTION
#define POSTACTION(M) fn_00b9d070(M, 0, (size_t) - 1, 0, (size_t)mem)
void mspace_free(mspace msp, void *mem) {
    if (mem != 0) {
        mchunkptr p = mem2chunk(mem);
        mstate fm = (mstate)msp;
        if (0) {
            USAGE_ERROR_ACTION(fm, p);
            return;
        }
        if (!PREACTION(fm)) {
            check_inuse_chunk(fm, p);
            if (RTCHECK(ok_address(fm, p) && ok_cinuse(p))) {
                size_t psize = chunksize(p);
                mchunkptr next = chunk_plus_offset(p, psize);
                if (!pinuse(p)) {
                    size_t prevsize = p->prev_foot;
                    if ((prevsize & IS_MMAPPED_BIT) != 0) {
                        prevsize &= ~IS_MMAPPED_BIT;
                        psize += prevsize + MMAP_FOOT_PAD;
                        if (CALL_MUNMAP((char *)p - prevsize, psize) == 0) fm->footprint -= psize;
                        goto postaction;
                    } else {
                        mchunkptr prev = chunk_minus_offset(p, prevsize);
                        psize += prevsize;
                        p = prev;
                        if (RTCHECK(ok_address(fm, prev))) {
                            if (p != fm->dv) {
#line 3322
                                unlink_chunk(fm, p, prevsize);
                            } else {
                                size_t nh = next->head;
                                if ((nh & INUSE_BITS) == INUSE_BITS) {
                                    fm->dvsize = psize;
                                    next->head = nh & ~PINUSE_BIT;
                                    set_size_and_pinuse_of_free_chunk(p, psize);
                                    goto postaction;
                                }
                            }
                        } else
                            goto erroraction;
                    }
                }
                if (RTCHECK(ok_next(p, next) && ok_pinuse(next))) {
                    if (!cinuse(next)) {
                        if (next == fm->top) {
                            size_t tsize = fm->topsize += psize;
                            fm->top = p;
                            p->head = tsize | PINUSE_BIT;
                            if (p == fm->dv) {
                                fm->dv = 0;
                                fm->dvsize = 0;
                            }
                            if (should_trim(fm, tsize)) sys_trim(fm, 0);
                            goto postaction;
                        } else if (next == fm->dv) {
                            size_t dsize = fm->dvsize += psize;
                            fm->dv = p;
                            set_size_and_pinuse_of_free_chunk(p, dsize);
                            goto postaction;
                        } else {
                            size_t nsize = chunksize(next);
                            psize += nsize;
#line 3358
                            unlink_chunk(fm, next, nsize);
                            set_size_and_pinuse_of_free_chunk(p, psize);
                            if (p == fm->dv) {
                                fm->dvsize = psize;
                                goto postaction;
                            }
                        }
                    } else
                        set_free_with_pinuse(p, psize, next);
#line 3368
                    insert_chunk(fm, p, psize);
                    check_free_chunk(fm, p);
                    goto postaction;
                }
            }
        erroraction:
            USAGE_ERROR_ACTION(fm, p);
        postaction:
            POSTACTION(fm);
        }
    }
}

#undef POSTACTION
#define POSTACTION(M) fn_00b9d070(M, bytes, (size_t) - 1, 1, (size_t)0)
void *fn_00ba043c(mstate m, size_t alignment, size_t bytes) {
    if ((int)alignment < 0) return 0;
    if (alignment <= MALLOC_ALIGNMENT) return internal_malloc(m, bytes);
    if (alignment < MIN_CHUNK_SIZE) alignment = MIN_CHUNK_SIZE;
    if ((alignment & (alignment - SIZE_T_ONE)) != 0) {
        size_t a = MALLOC_ALIGNMENT << 1;
        while (a < alignment)
            a <<= 1;
        alignment = a;
    }
    if (bytes >= MAX_REQUEST - alignment) {
        if (m != 0) {
        }
    } else {
        size_t nb = request2size(bytes);
        size_t req = nb + alignment + MIN_CHUNK_SIZE - CHUNK_OVERHEAD;
        char *mem = (char *)internal_malloc(m, req);
        if (mem != 0) {
            void *leader = 0;
            void *trailer = 0;
            mchunkptr p = mem2chunk(mem);
            if (PREACTION(m)) return 0;
            if ((((size_t)(mem)) % alignment) != 0) {
                char *br = (char *)mem2chunk((size_t)(((size_t)(mem + alignment - SIZE_T_ONE)) & -alignment));
                char *pos = ((size_t)(br - (char *)(p)) >= MIN_CHUNK_SIZE) ? br : br + alignment;
                mchunkptr newp = (mchunkptr)pos;
                size_t leadsize = pos - (char *)(p);
                size_t newsize = chunksize(p) - leadsize;
                if (is_mmapped(p)) {
                    newp->prev_foot = p->prev_foot + leadsize;
                    newp->head = (newsize | CINUSE_BIT);
                } else {
                    set_inuse(m, newp, newsize);
                    set_inuse(m, p, leadsize);
                    leader = chunk2mem(p);
                }
                p = newp;
            }
            if (!is_mmapped(p)) {
                size_t size = chunksize(p);
                if (size > nb + MIN_CHUNK_SIZE) {
                    size_t remainder_size = size - nb;
                    mchunkptr remainder = chunk_plus_offset(p, nb);
                    set_inuse(m, p, nb);
                    set_inuse(m, remainder, remainder_size);
                    trailer = chunk2mem(remainder);
                }
            }
#line 3004
            assert(chunksize(p) >= nb);
            assert((((size_t)(chunk2mem(p))) % alignment) == 0);
            check_inuse_chunk(m, p);
            POSTACTION(m);
            if (leader != 0) {
                internal_free(m, leader);
            }
            if (trailer != 0) {
                internal_free(m, trailer);
            }
            return chunk2mem(p);
        }
    }
    return 0;
}

#undef POSTACTION
#define POSTACTION(M) fn_00b9d070(M, bytes, (size_t) - 1, 2, (size_t)oldmem)
void *fn_00ba0738(mstate m, void *oldmem, size_t bytes) {
    if (bytes >= MAX_REQUEST) {

        return 0;
    }
    if (!PREACTION(m)) {
        mchunkptr oldp = mem2chunk(oldmem);
        size_t oldsize = chunksize(oldp);
        mchunkptr next = chunk_plus_offset(oldp, oldsize);
        mchunkptr newp = 0;
        void *extra = 0;
        if (RTCHECK(ok_address(m, oldp) && ok_cinuse(oldp) && ok_next(oldp, next) && ok_pinuse(next))) {
            size_t nb = request2size(bytes);
            if (oldsize >= nb) {
                size_t rsize = oldsize - nb;
                newp = oldp;
                if (rsize >= MIN_CHUNK_SIZE) {
                    mchunkptr remainder = chunk_plus_offset(newp, nb);
                    set_inuse(m, newp, nb);
                    set_inuse(m, remainder, rsize);
                    extra = chunk2mem(remainder);
                }
            } else if (next == m->top && oldsize + m->topsize > nb) {
                size_t newsize = oldsize + m->topsize;
                size_t newtopsize = newsize - nb;
                mchunkptr newtop = chunk_plus_offset(oldp, nb);
                set_inuse(m, oldp, nb);
                newtop->head = newtopsize | PINUSE_BIT;
                m->top = newtop;
                m->topsize = newtopsize;
                newp = oldp;
            }
        } else {
            USAGE_ERROR_ACTION(m, oldmem);
            POSTACTION(m);
            return 0;
        }
        POSTACTION(m);
        if (newp != 0) {
            if (extra != 0) {
                internal_free(m, extra);
            }
            check_inuse_chunk(m, newp);
            return chunk2mem(newp);
        } else {
            void *newmem = internal_malloc(m, bytes);
            if (newmem != 0) {
                size_t oc = oldsize - overhead_for(oldp);
                memcpy(newmem, oldmem, (oc < bytes) ? oc : bytes);
                internal_free(m, oldmem);
            }
            return newmem;
        }
    }
    return 0;
}

/* Realloc with an alignment. Not exact yet: one move is two instructions early. */
void *fn_00ba0988(mstate m, void *oldmem, size_t bytes, size_t alignment) {
    if (oldmem == 0) return fn_00ba043c(m, alignment, bytes);
    {
        size_t oldsize = chunksize(mem2chunk(oldmem));
        if (((size_t)oldmem & (alignment - 1)) == 0 && oldsize >= bytes)
            return fn_00ba0738(m, oldmem, bytes);
        else {
            void *newmem = fn_00ba043c(m, alignment, bytes);
            if (newmem != 0) {
                memcpy(newmem, oldmem, oldsize < bytes ? oldsize : bytes);
                internal_free(m, oldmem);
            }
            return newmem;
        }
    }
}

void *fn_00ba0ad8(mspace msp, size_t n_elements, size_t elem_size) {
    void *mem;
    size_t req = 0;
    mstate ms = (mstate)msp;
    if (0) {
        USAGE_ERROR_ACTION(ms, ms);
        return 0;
    }
    if (n_elements != 0) {
        req = n_elements * elem_size;
        if (((n_elements | elem_size) & ~(size_t)0xffff) && (req / n_elements != elem_size)) req = MAX_SIZE_T;
    }
    mem = internal_malloc(ms, req);
    if (mem != 0 && 1) memset(mem, 0, req);
    return mem;
}

static mstate init_user_mstate(char *tbase, size_t tsize) {
    size_t msize = pad_request(sizeof(struct malloc_state));
    mchunkptr mn;
    mchunkptr msp = align_as_chunk(tbase);
    mstate m = (mstate)(chunk2mem(msp));
    memset(m, 0, msize);
    msp->head = (msize | PINUSE_BIT | CINUSE_BIT);
    m->seg.base = m->least_addr = tbase;
    m->seg.size = m->footprint = m->max_footprint = tsize;
    m->magic = mparams.magic;
    m->mflags = mparams.default_mflags | USE_NONCONTIGUOUS_BIT;
    init_bins(m);
    mn = next_chunk(mem2chunk(m));
    init_top(m, mn, (size_t)((tbase + tsize) - (char *)mn) - TOP_FOOT_SIZE);
    check_top_chunk(m, m->top);
    return m;
}

void *fn_00ba0be8(void *base, size_t tsize) {
    mstate m = 0;
    size_t msize = pad_request(sizeof(struct malloc_state));
    init_mparams();
    if (tsize > msize + TOP_FOOT_SIZE && tsize < (size_t) - (msize + TOP_FOOT_SIZE + mparams.page_size)) {
        char *tbase = (char *)base;
        m = init_user_mstate(tbase, tsize);
        if (sys_lwmutex_create(&m->mutex, g_011bf108_)) ABORT;
    }
    return (void *)m;
}
