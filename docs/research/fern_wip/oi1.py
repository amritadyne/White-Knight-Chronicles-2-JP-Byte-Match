import bat,re,os,itertools
S=os.environ['S']; b=open(S+'/keep/b1628.cpp').read()
print([l[:150] for l in b.split('\n') if 'push' in l or 'casr' in l])
L=[];I=[]
i=re.search(r'(?m)^static inline void push.*\n',b)
for O in ('u32','int','X*'):
 for lr in ('u32','int','X*'):
  C_=['R cs(P p, O o, O n) { do { R r = (R)__lwarx(PP); if (r != (R)o) return r; } while (!__stwcx(PP, (u32)n)); return (R)o; }',
   'R cs(P p, O o, O n) { R r; for (;;) { r = (R)__lwarx(PP); if (r != (R)o) break; if (__stwcx(PP, (u32)n)) { r = (R)o; break; } } return r; }',
   'R cs(P p, O o, O n) { R r; do { r = (R)__lwarx(PP); if (r != (R)o) goto e; } while (!__stwcx(PP, (u32)n)); r = (R)o; e: return r; }',
   'R cs(P p, O o, O n) { R r; do { r = (R)__lwarx(PP); if (r != (R)o) return r; } while (!__stwcx(PP, (u32)n)); return r; }',
   'R cs(P p, O o, O n) { R r = (R)o; do { R q = (R)__lwarx(PP); if (q != (R)o) { r = q; break; } } while (!__stwcx(PP, (u32)n)); return r; }',
   'bool cs2(P p, O* o, O n) { O e = *o; do { O r = (O)__lwarx(PP); if (r != e) { *o = r; return false; } } while (!__stwcx(PP, (u32)n)); return true; }',
   'void cs3(P p, O o, O n, R* out) { R r; do { r = (R)__lwarx(PP); if (r != (R)o) { *out = r; return; } } while (!__stwcx(PP, (u32)n)); *out = (R)o; }']
  for c in C_:
   for P,PP in (('volatile u32*','p'),('X* volatile*','(volatile u32*)p')):
    ld='(O)ld(PH)'.replace('PH','(volatile u32*)h')
    call='cs(h, o, (O)x)'
    U=['O o; do { o = LD; x->nx = (X*)o; } while (unlikely(CALL != (R)o));','O o; R q; do { o = LD; x->nx = (X*)o; q = CALL; } while (unlikely(q != (R)o));','for (;;) { O o = LD; x->nx = (X*)o; if (likely(CALL == (R)o)) break; }','for (;;) { O o = LD; x->nx = (X*)o; if (likely(CALL == (R)o)) return; }','O o; do { o = LD; x->nx = (X*)o; } while (CALL != (R)o);','O o; do { o = LD; x->nx = (X*)o; } while (unlikely((X*)CALL != (X*)o));','O o; do { o = LD; x->nx = (X*)o; } while (unlikely((O)CALL != (O)x->nx));','O o; bool k; do { o = LD; x->nx = (X*)o; k = CALL == (R)o; } while (unlikely(!k));']
    if 'cs3' in c: U=['O o; R q; do { o = LD; x->nx = (X*)o; cs3(h, o, (O)x, &q); } while (unlikely(q != (R)o));']
    if 'cs2' in c: U=['O o; O q; do { o = LD; x->nx = (X*)o; q = o; } while (unlikely(!cs2(h, &q, (O)x)));','O o; O q; do { o = LD; x->nx = (X*)o; q = o; cs2(h, &q, (O)x); } while (unlikely(q != o));']
    for u in U:
      s=('static inline '+c+'\nstatic inline void push(P h, X* x) { '+u+' }\n').replace('CALL',call).replace('LD',ld).replace('PP',PP)
      s=re.sub(r'\bP\b',P,s); s=re.sub(r'\bR\b',lr,s); s=re.sub(r'\bO\b',O,s)
      f=b[:i.start()]+s+b[i.end():]
      if P!='volatile u32*': f=f.replace('push(&t->hd','push((X* volatile*)&t->hd')
      L.append(f); I.append(s)
r,o=bat.sweep_('00ad1628',L,700); print(I[o[0]])
z=[L[i].replace('unlikely(cs(h, o, (u32)x) != (int)o)','unlikely((int)o != cs(h, o, (u32)x))') for i in o[:12]]+[L[i].replace('r != (int)o','(int)o != r') for i in o[:12]]+[L[i].replace('unlikely(cs(h, o, (u32)x) != (int)o)','unlikely((u32)cs(h, o, (u32)x) != o)') for i in o[:12]]
z+=[re.sub(r'unlikely\((cs\(.*?\)) != (\([^)]*\)o)\)',r'unlikely(\2 != \1)',L[i]) for i in o[:40]]
r2,o2=bat.sweep_('00ad1628',z,500); open('build/try/z8.cpp','w').write(z[o2[0]])
import pad; pad.solve('00ad1628',z[o2[0]])
