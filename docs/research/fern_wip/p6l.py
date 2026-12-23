import p6k; from p6k import *
PG=dict(C); C.clear()
C['00e72b78']=[]
s=PF['00e72b78'][0][1]
for k,x in enumerate(('int k = n; n = k + 1; d[k] = x;','T* q = &d[n++]; *q = x;','d[n++] = x;')):
  t=s.replace('struct Cb {','template <> inline void Hk<vf>::push(const vf& x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 16); %s }\nstruct Cb {'%x).replace('d[n] = x; n++;','d[n++] = x;').replace('t->c->vb += 80; t->c->nc += 1; t->c->ni += 3;','Cb* c = t->c; c->vb += 80; c->nc += 1; c->ni += 3;')
  C['00e72b78']+=[(str(k),t)]
s0=PF['00ca0220'][0][1]
C['00ca0220']=[]
o='char* q = bf; for (int i = 0; i < k; i++) { %s q += 8; }'%sws
for k,x in enumerate(('char* q = bf; for (int i = 0; i < k; i++) { for (int j = 0; j < 4; j++) sw(q[j], q[7 - j]); q += 8; }',
 'for (int i = 0; i < k; i++) { char* q = bf + i * 8; for (int j = 0; j < 4; j++) sw(q[j], q[7 - j]); }',
 'char* q = bf; for (int i = 0; i < k; i++) { char* e = q + 7; sw(*q, *e); sw(q[1], q[6]); sw(q[2], q[5]); sw(q[3], q[4]); q = e + 1; }',
 'char* q = bf; for (int i = 0; i < k; i++) { char* a = q; char* b = q + 7; for (; a < b; a++, b--) sw(*a, *b); q += 8; }',
 'char* q = bf, *a = bf + 1, *b = bf + 2, *c = bf + 3, *e = bf + 4, *f = bf + 5, *g = bf + 6, *h = bf + 7; for (int i = 0; i < k; i++) { sw(*q, *h); sw(*a, *g); sw(*b, *f); sw(*c, *e); q += 8; a += 8; b += 8; c += 8; e += 8; f += 8; g += 8; h += 8; }')):
  C['00ca0220']+=[(str(k),s0.replace(o,x)),(str(k)+'v',s0.replace(o,x).replace('char bf[512];','long long bg[64]; char* bf = (char*)bg;'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,4,50)
    except Exception as e: print(a,'EXC',str(e)[:200])
