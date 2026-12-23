import o4q; from o4q import *
C.clear()
s=OP['00af79bc'][0][1].replace('R* r; if (q->r) r = q->r; else r = t->p->r;','@@').replace('int a, b, c; R* r;','QA a; int b, c; QR r;')
C['00af79bc']=[]
for qa in ('int','void*'):
  for qr in ('int','R*'):
    for i,x in enumerate(('R* r = q->r ? (R*)q->r : t->p->r;','R* r = q->r == 0 ? t->p->r : (R*)q->r;','R* r = t->p->r; if (q->r) r = (R*)q->r;','R* r = (R*)q->r; if (r == 0) r = t->p->r;','R* r = (R*)q->r; if (!has(q)) r = t->p->r;','R* r = has(q) ? (R*)q->r : t->p->r;')):
      C['00af79bc'].append((qa+qr+str(i),s.replace('@@',x).replace('QA',qa).replace('QR',qr).replace('extern char stub_K1','static inline bool has(Q* q) { return q->r != 0; }\nextern char stub_K1')))
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    go(a,it,6,30)
