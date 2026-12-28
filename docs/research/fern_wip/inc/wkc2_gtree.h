#ifndef WKC2_GTREE_H
#define WKC2_GTREE_H
/* The red-black tree behind std::map/std::set, with the counted references
   (Ref<N>) it holds, for insert and erase. GT_ERASE_AI: always_inline where
   erase is inlined in its caller. */
#include "wkc2_gstring.h"
#ifndef GT_ERASE_AI
#define GT_ERASE_AI
#endif

extern "C" { void* fn_000f3574(void* heap, u32 size, u32 align); void fn_000f3500(void* heap, void* p, u32 size); void fn_00bc3750(void* p); void fn_00bc37f0(void* p); }
inline void* operator new(sz, void* p) throw() { return p; }
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
struct RefArr { void* p; ~RefArr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem { int k; RefArr a; };
struct RefBase { ~RefBase() {} };
template <int N> struct RefBlock : RefBase {
    int n; RefItem e[N];
    ~RefBlock() {}
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void rel() { if (release() == 0) delete this; }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref {
    RefBlock<N>* p;
    void free() { if (p) { p->rel(); p = 0; } }
    Ref() { p = 0; }
    Ref(const Ref& o) { p = o.p; if (p) p->addref(); }
    ~Ref() { free(); }
    Ref& operator=(const Ref& o) { if (this != &o) { free(); p = o.p; if (p) p->addref(); } return *this; }
};
template <int H> struct Alloc {
    template <class T> static T* allocate(u32 n) { return (T*)fn_000f3574((void*)H, n * sizeof(T), 16); }
    template <class T> static void destroy(T* p) { p->~T(); }
    template <class T> static void deallocate(T* p, u32 n) { fn_000f3500((void*)H, p, n * sizeof(T)); }
};
template <class V, class A> struct Tree {
    struct Node {
        Node *l, *p, *r; V v; char c, nil;
        Node(Node* l_, Node* p_, Node* r_, const V& v_, char c_) : l(l_), p(p_), r(r_), v(v_), c(c_), nil(0) {}
    };
    typedef Node* NP; typedef NP& NR; typedef char& CR;
    enum { RED, BLACK };
    struct It { NP n; It(NP n_) : n(n_) {} It() {}
        It& operator++() { inc(); return *this; }
        void inc() {
            if (I(n)) ;
            else if (!I(R(n))) n = mn(R(n));
            else { NP q; while (!I(q = P(n)) && n == R(q)) n = q; n = q; }
        }
    };
    A al; NP head; u32 size;
    static NR L(NP n) { return (NR)n->l; }
    static NR P(NP n) { return (NR)n->p; }
    static NR R(NP n) { return (NR)n->r; }
    static CR C(NP n) { return (CR)n->c; }
    static CR I(NP n) { return (CR)n->nil; }
    NR root() const { return P(head); }
    NR lm() const { return L(head); }
    NR rm() const { return R(head); }
    static u32 maxs() { u32 n = (u32)-1 / sizeof(V); return 0 < n ? n : 1; }
    u32 max_size() const { return maxs(); }
    static NP mx(NP n) { while (!I(R(n))) n = R(n); return n; }
    static NP mn(NP n) { while (!I(L(n))) n = L(n); return n; }
    NP buy(NP l, NP p, NP r, const V& v, char c) {
        NP w = al.template allocate<Node>(1);
        new (w) Node(l, p, r, v, c);
        return w;
    }
    void lrot(NP w) {
        NP q = R(w); R(w) = L(q);
        if (!I(L(q))) P(L(q)) = w;
        P(q) = P(w);
        if (w == root()) root() = q;
        else if (w == L(P(w))) L(P(w)) = q;
        else R(P(w)) = q;
        L(q) = w; P(w) = q;
    }
    void rrot(NP w) {
        NP q = L(w); L(w) = R(q);
        if (!I(R(q))) P(R(q)) = w;
        P(q) = P(w);
        if (w == root()) root() = q;
        else if (w == R(P(w))) R(P(w)) = q;
        else L(P(w)) = q;
        R(q) = w; P(w) = q;
    }
    It insert(bool left, NP w, const V& v);
    GT_ERASE_AI It erase(It w);
};
template <class V, class A> typename Tree<V, A>::It Tree<V, A>::insert(bool left, NP w, const V& v) {
    if (max_size() - 1 <= size) throw std::length_error("map/set<T> too long");
    NP nn = buy(head, w, head, v, RED);
    ++size;
    if (w == head) { root() = nn; lm() = nn, rm() = nn; }
    else if (left) { L(w) = nn; if (w == lm()) lm() = nn; }
    else { R(w) = nn; if (w == rm()) rm() = nn; }
    for (NP n = nn; C(P(n)) == RED;)
        if (P(n) == L(P(P(n)))) {
            w = R(P(P(n)));
            if (C(w) == RED) { C(P(n)) = BLACK; C(w) = BLACK; C(P(P(n))) = RED; n = P(P(n)); }
            else {
                if (n == R(P(n))) { n = P(n); lrot(n); }
                C(P(n)) = BLACK; C(P(P(n))) = RED; rrot(P(P(n)));
            }
        } else {
            w = L(P(P(n)));
            if (C(w) == RED) { C(P(n)) = BLACK; C(w) = BLACK; C(P(P(n))) = RED; n = P(P(n)); }
            else {
                if (n == L(P(n))) { n = P(n); rrot(n); }
                C(P(n)) = BLACK; C(P(P(n))) = RED; lrot(P(P(n)));
            }
        }
    C(root()) = BLACK;
    return It(nn);
}
template <class T> inline void swp(T& a, T& b) { T t = a; a = b; b = t; }
template <class V, class A> typename Tree<V, A>::It Tree<V, A>::erase(It w) {
    if (I(w.n)) throw std::out_of_range("invalid map/set<T> iterator");
    NP e = w.n;
    ++w;
    NP f, fp, q = e;
    if (I(L(q))) f = R(q);
    else if (I(R(q))) f = L(q);
    else { q = w.n; f = R(q); }
    if (q == e) {
        fp = P(e);
        if (!I(f)) P(f) = fp;
        if (root() == e) root() = f;
        else if (L(fp) == e) L(fp) = f;
        else R(fp) = f;
        if (lm() == e) lm() = I(f) ? fp : mn(f);
        if (rm() == e) rm() = I(f) ? fp : mx(f);
    } else {
        P(L(e)) = q; L(q) = L(e);
        if (q == R(e)) fp = q;
        else {
            fp = P(q);
            if (!I(f)) P(f) = fp;
            L(fp) = f; R(q) = R(e); P(R(e)) = q;
        }
        if (root() == e) root() = q;
        else if (L(P(e)) == e) L(P(e)) = q;
        else R(P(e)) = q;
        P(q) = P(e);
        swp(C(q), C(e));
    }
    if (C(e) == BLACK) {
        for (; f != root() && C(f) == BLACK; fp = P(f))
            if (f == L(fp)) {
                q = R(fp);
                if (C(q) == RED) { C(q) = BLACK; C(fp) = RED; lrot(fp); q = R(fp); }
                if (I(q)) f = fp;
                else if (C(L(q)) == BLACK && C(R(q)) == BLACK) { C(q) = RED; f = fp; }
                else {
                    if (C(R(q)) == BLACK) { C(L(q)) = BLACK; C(q) = RED; rrot(q); q = R(fp); }
                    C(q) = C(fp); C(fp) = BLACK; C(R(q)) = BLACK; lrot(fp); break;
                }
            } else {
                q = L(fp);
                if (C(q) == RED) { C(q) = BLACK; C(fp) = RED; rrot(fp); q = L(fp); }
                if (I(q)) f = fp;
                else if (C(R(q)) == BLACK && C(L(q)) == BLACK) { C(q) = RED; f = fp; }
                else {
                    if (C(L(q)) == BLACK) { C(R(q)) = BLACK; C(q) = RED; lrot(q); q = L(fp); }
                    C(q) = C(fp); C(fp) = BLACK; C(L(q)) = BLACK; rrot(fp); break;
                }
            }
        C(f) = BLACK;
    }
    al.destroy(&e->v);
    al.deallocate(e, 1);
    if (0 < size) --size;
    return w;
}
#endif
