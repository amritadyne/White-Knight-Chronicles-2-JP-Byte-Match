def gen(R):
    sw=R(['bool','int','bool','u8'])
    acc=R(['a[X]','a[X]','a[X]','M->list[X]','at(X)'])
    A=lambda x: acc.replace('X',x)
    swp=R(['{ R t = P; P = Q; Q = t; }','swap(P, Q);','R t = P; P = Q; Q = t;','swp(&P, &Q);'])
    f1=R([0,1]); f2=R([0,1,2])
    def body(p,q,cond):
        s=R(['if (C) { S sw = true; }','if (C) { sw = true; S }','if (!(D)) { S sw = true; }'])
        d='%s.key < %s.key'%(p,q); c='%s.key >= %s.key'%(p,q)
        if R([0,1]): c='%s.key <= %s.key'%(q,p); d='%s.key > %s.key'%(q,p)
        return s.replace('C',c).replace('D',d).replace('S',swp.replace('P',p).replace('Q',q))
    ptr1=R([0,1,2])
    if ptr1==1: b1='R& x = %s; R& y = %s; '%((A('i - 1'),A('i')) if f1 else (A('i'),A('i + 1')))+body('x','y',0)
    else: b1=body(*((A('i - 1'),A('i')) if f1 else (A('i'),A('i + 1'))),0)
    l1=('for (int i = lo + 1; i <= hi; i++) { %s }' if f1 else 'for (int i = lo; i < hi; i++) { %s }')%b1
    if R([0,1]): l1=l1.replace('i <= hi','hi >= i').replace('i < hi','hi > i')
    pr=[(A('j'),A('j + 1')),(A('j - 1'),A('j')),(A('j'),A('j + 1'))][f2]
    b2=body('x','y',0) if ptr1==1 else body(*pr,0)
    if ptr1==1: b2='R& x = %s; R& y = %s; '%pr+b2
    l2=['for (int j = hi - 1; j >= lo; j--) { %s }','for (int j = hi; j > lo; j--) { %s }','for (int j = hi - 1; lo <= j; j--) { %s }'][f2]%b2
    dec=R(['int lo = 0; int hi = N - 1;','int hi = N - 1; int lo = 0;'])
    n=R(['M->n','n_'])
    outer=R(['bool_ sw; do { sw = false; L1 if (!sw) break; hi--; sw = false; L2 lo++; } while (sw);','for (;;) { bool_ sw = false; L1 if (!sw) break; hi--; sw = false; L2 if (!sw) break; lo++; }','bool_ sw = true; while (sw) { sw = false; L1 if (!sw) break; hi--; sw = false; L2 lo++; }','bool_ sw; do { sw = false; L1 if (sw) { hi--; sw = false; L2 lo++; } } while (sw);','for (;;) { bool_ sw = false; L1 if (!sw) break; hi--; sw = false; L2 lo++; if (!sw) break; }','while (1) { bool_ sw = false; L1 if (!sw) return 1; hi--; sw = false; L2 if (!sw) return 1; lo++; }'])
    pa='R* a = M->list; ' if 'a[' in acc else ''
    where=R([1,1,1,0,2]) if pa else 0
    if where==1: l1='{ '+pa+l1+' }'; l2='{ '+pa+l2+' }'
    o=outer.replace('bool_',sw).replace('L1',l1).replace('L2',l2)
    if where==2: o=o.replace('sw = false;','sw = false; '+pa,1)
    core=(pa if where==0 else '')+dec.replace('N',n)+' '+o
    wrap=R([0,1,2,3]) 
    g=R(['if (!M->ok) return 0; if (!M->list) return 0; if (!M->n) return 0;','if (!M->ok || !M->list || !M->n) return 0;'])
    cnt='int n_ = M->n; ' if n=='n_' else ''
    extra=''
    if wrap in(1,2) and 'M->list[' not in acc and 'at(' not in acc:
        k=core.replace('M->list','l_').replace('M->n','n_')
        extra='static inline void sort(R* l_, int n_) { '+k+' }\n'; b=g+' sort(M->list, M->n); return 1;'
        if 'return 1' in o: extra=extra.replace('return 1','return')
    else: b=g+' '+cnt+core+' return 1;'
    pads=R(range(3)); ot=R(['Q*','u32','Q*']); nt=R(['int','u32','int'])
    return ('#include "wkc2.h"\n'+''.join(f'extern int pad_{i};\n' for i in range(pads))+'struct Q; '+R(['struct R { u32 a; u32 key; u32 c[2]; };','struct R { u32 a; u32 key; char c[8]; };','struct R { u32 a; u32 key; u32 c, d; };'])+'\nstruct G { char p[216]; '+('u32' if ot=='bool' else ot)+' ok; u32 q; '+nt+' n; R* list; };\nextern G* M;\nstatic inline R& at(int i) { return M->list[i]; }\nstatic inline void swap(R& x, R& y) { R t = x; x = y; y = t; }\nstatic inline void swp(R* x, R* y) { R t = *x; *x = *y; *y = t; }\n'+extra+'extern "C" int fn_00473158() { '+b+' }\n')
