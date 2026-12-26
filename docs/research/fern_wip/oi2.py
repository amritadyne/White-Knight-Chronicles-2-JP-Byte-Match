import bat,re,os,itertools,pad
b=open('build/try/z8.cpp').read()
i=re.search(r'(?m)^static inline int cs\(.*\nstatic inline void push.*\n',b); L=[]
for e in ('int e = (int)o; ','const int e = o; ',''):
 E='e' if e else '(int)o'
 for cmp1 in ('E != r','r != E'):
  for rt in ('E','r'):
   for ls in ('R { do { int r = (int)__lwarx(p); if (C) return r; } while (!__stwcx(p, n)); return X; }','R { int r; do { r = (int)__lwarx(p); if (C) return r; } while (!__stwcx(p, n)); return X; }','R { int r; do { r = (int)__lwarx(p); if (C) goto q; } while (!__stwcx(p, n)); r = X; q: return r; }'):
    if rt=='r' and '{ int r = ' in ls: continue
    c=ls.replace('R {','{ '+e).replace('C',cmp1).replace('X',rt).replace('E',E)
    for sg in ('int cs(volatile u32* p, u32 o, u32 n) ','int cs(volatile u32* p, int o, u32 n) ','int cs(volatile u32* p, const u32& o, u32 n) '):
     for u in ('u32 o; do { o = ld(h); x->nx = (X*)o; } while (unlikely(A));','int o; do { o = (int)ld(h); x->nx = (X*)o; } while (unlikely(A));','for (;;) { u32 o = ld(h); x->nx = (X*)o; if (likely(!(A))) break; }','X* o; do { o = (X*)ld(h); x->nx = o; } while (unlikely(A));','u32 o; int q, w; do { o = ld(h); w = (int)o; x->nx = (X*)o; q = cs(h, o, (u32)x); } while (unlikely(w != q));'):
      for A in ('(int)o != cs(h, (u32)o, (u32)x)','cs(h, (u32)o, (u32)x) != (int)o','(u32)o != (u32)cs(h, (u32)o, (u32)x)','(X*)cs(h, (u32)o, (u32)x) != (X*)o','(X*)o != (X*)cs(h, (u32)o, (u32)x)'):
       if 'A' not in u and A[0]!='(': continue
       L.append(b[:i.start()]+'static inline '+sg+c+'\nstatic inline void push(volatile u32* h, X* x) { '+u.replace('A',A)+' }\n'+b[i.end():])
L=list(dict.fromkeys(L)); r,o=bat.sweep_('00ad1628',L,500); print(re.search(r'(?m)^static inline int cs\(.*\nstatic inline void push.*\n',L[o[0]])[0])
if r[o[0]]==0: pad.solve('00ad1628',L[o[0]])
