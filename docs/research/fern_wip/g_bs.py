def gen(R):
    ct=R(['int','u32']); it=R(['int','u32','int','s16'][:3])
    dec=R(['int lo = 0; int hi = N - 1;','int hi = N - 1; int lo = 0;','int lo, hi; lo = 0; hi = N - 1;','int hi, lo; hi = N - 1; lo = 0;','int lo = 0, hi = N; hi--;'])
    n=R(['a->n','size()','a->n'])
    mdecl=R(['','int m; ','','int m = 0; '])
    ddecl=R([0,1])
    M='' if mdecl else 'int '
    mid=R(['((hi - lo + 1) >> 1) + lo','lo + ((hi - lo + 1) >> 1)','mid(lo, hi)','half(hi - lo + 1) + lo','lo + half(hi - lo + 1)','((hi - lo + 1) >> 1) + lo'])
    ms=R([f'{M}m = {mid};',f'{M}m = (hi - lo + 1) >> 1; m += lo;',f'int d = hi - lo + 1; {M}m = (d >> 1) + lo;',f'int d = (hi - lo + 1) >> 1; {M}m = lo + d;',f'{M}m = {mid};'])
    src=R(['a->list[m]','at(a, m)','a->at(m)','a->list[(u32)m]','p[m]','a->list[m]'])
    el=R(['p','r','x','k'])
    eq=R(['EK == key','key == EK','cmp(key, EK) == 0','EK == key']); lt=R(['key < EK','EK > key','key < EK','(u32)key < (u32)EK'])
    ret=R(['return X;','return X;','{ res = X; break; }'])
    upd=R(['if (LT) hi = m - 1; else lo = m + 1;','if (!(LT)) lo = m + 1; else hi = m - 1;','if (LT) { hi = m - 1; } else { lo = m + 1; }','if (LT) hi = --m; else lo = ++m;','if (LT) { hi = m - 1; continue; } lo = m + 1;'])
    A={'p':(f'I* e = &{src};','e->key','e'),'r':(f'I& e = {src};','e.key','&e'),'x':('',src+'.key','&'+src),'k':(f'u32 kk = {src}.key;','kk','&'+src)}[el]
    order=R(['EQ U','EQ else U','L3'])
    ret=ret.replace('X',A[2])
    if order=='L3': body=f'if ({eq}) {ret} else if ({lt}) hi = m - 1; else lo = m + 1;'
    else: body=order.replace('EQ',f'if ({eq}) {ret}').replace('U',upd.replace('LT',lt))
    body=body.replace('EK',A[1])
    lp=R(['while (lo <= hi) { Q }','while (hi >= lo) { Q }','for (; lo <= hi;) { Q }','if (lo <= hi) { do { Q } while (lo <= hi); }','while (!(lo > hi)) { Q }','while (lo <= hi) { Q }','for (;;) { if (lo > hi) break; Q }','while (1) { if (hi < lo) return 0; Q }'])
    lp=lp.replace('Q',f'{ms} {A[0]} {body}')
    pl='I* p = a->list; ' if src=='p[m]' else ''
    res='I* res = 0; ' if 'res' in ret else ''
    wrap=R([0,1,2,1])
    inner=f'{res}{pl}{(mdecl+dec) if ddecl else (dec+" "+mdecl)} {lp} return {"res" if res else "0"};'
    rd=R(['if (!ok) return false; if (!res_) return false; if (!list) return false; if (!n) return false; return fn_0037a360(res_);','return ok && res_ && list && n && fn_0037a360(res_);','if (!ok || !res_ || !list || !n) return false; return fn_0037a360(res_);'])
    guard=R(['if (!a->ready()) return 0;','if (!a->ready()) return 0;','if (a->ready() == false) return 0;'])
    pads=R(range(4))
    inner=inner.replace('N ',n+' ').replace('N;',n+';')
    kt=R(['u32 key','const u32& key','int key','u32 key'])
    if wrap==1: f='static inline I* search(A* a, '+kt+') { '+inner.replace('size()','a->size()')+' }\n'; b=guard+' return search(a, key);'
    elif wrap==2: f='static inline I* search(A* a, '+kt+') { '+guard+' '+inner.replace('size()','a->size()')+' }\n'; b='return search(a, key);'
    else: f=''; b=guard+' '+inner.replace('size()','a->size()')
    return ('#include "wkc2.h"\n'+''.join(f'extern int pad_{i};\n' for i in range(pads))+'struct Q; extern "C" bool fn_0037a360(Q*);\nstruct I { '+ct+' key; u32 b, c; };\nstatic inline int mid(int lo, int hi) { return lo + ((hi - lo + 1) >> 1); }\nstatic inline int half(int n) { return n >> 1; }\nstatic inline int cmp(u32 a, u32 b) { return a == b ? 0 : a < b ? -1 : 1; }\n'
     'struct A { char p[60]; Q* res_; I* list; u32 x; int n; char q[27]; u8 ok; inline int size() const { return n; } inline I& at(int i) { return list[i]; } inline bool ready() { '+rd+' } };\nstatic inline I& at(A* a, int i) { return a->list[i]; }\n'+f+
     'extern "C" I* fn_00438f0c(A* a, u32 key) { '+b+' }\n')
