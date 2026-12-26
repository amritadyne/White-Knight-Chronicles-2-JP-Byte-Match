import nr4,random; from nr4 import *
F.clear(); random.seed(int(os.environ.get('SEED','1')))
import sys
def gen():
    rc=random.choice
    n=rc(['n','n','t->n'])
    tp=rc(['R* t','volatile R* t','u32 tt','const R* t','u64 tt'])
    b='(u32)t->d' if 'tt' not in tp else '(u32)(tt + 128)'
    st=rc(['(u32)&t->d[y]','(u32)t->d + y * 8']) if 'tt' not in tp else '(u32)(tt + 128 + y * 8)'
    nt=n.replace('t->n','((R*)(u32)tt)->n') if 'tt' in tp else n
    ndef='u32 n = %s; '%('t->n' if 'tt' not in tp else '((R*)(u32)tt)->n') if n=='n' else ''
    np_=rc([0,0,1])
    if np_: nt='n'; ndef=''
    nc=rc(['u32 cnt = x > y ? x - y : N + x - y;','u32 cnt; if (x > y) cnt = x - y; else cnt = N + x - y;','int cnt = x > y ? x - y : N + x - y;','u32 cnt = x > y ? x - y : x + N - y;'])
    dcl=['u32 c = cnt;','u32 num = 0;','u32 tot = 0;','u64* p = d->list;','u32 i = y;','u32 ea = %s;'%st]; random.shuffle(dcl)
    it=rc(KC[:3]+KC[:1]).replace('n - i','N - i').replace('> n','> N').replace('n)','N)')
    b1=rc([B1,B2,BB[4]])
    dd=['*p++ = ((u64)sz << 32) | ea;','c -= k;','tot += al;','num++;']
    if rc([0,1]): random.shuffle(dd)
    if rc([0,0,1]): dd=[x.replace('*p++ =','p[num] =') if 'p++' in x else x for x in dd]; dd=[x for x in dd if x!='num++;']+['num++;']
    e_=rc(['u32 j = i + k; ea = N > j ? ea + sz : B; i = j % N; ','u32 j = i + k; if (N > j) ea = ea + sz; else ea = B; i = j % N; ','u32 j = i + k; i = j % N; ea = N > j ? ea + sz : B; ','u32 ne = N > i + k ? ea + sz : B; i = (i + k) % N; ea = ne; ','u32 j = i + k; ea = j < N ? ea + sz : B; i = j % N; ','u32 j = i + k; ea = j >= N ? B : ea + sz; i = j % N; '])
    lp=rc(['while (c) { @ }','while (c != 0) { @ }','for (; c; ) { @ }'])
    ds=['d->t = (R*)t;' if 'tt' not in tp else 'd->t = (R*)(u32)tt;','d->e = e;','d->num = cnt;','d->c = g;','d->g = h;','d->cnt = num;','d->tot = tot;']
    if rc([0,1]): random.shuffle(ds)
    rt=rc([0,1])
    fn='static inline %s mk(DL* d, %s, u32 x, u32 y, u32 e, u16 h, u16 g%s) { %s%s %s %s %s %s }\n'%('u32' if rt else 'void',tp,', u32 n' if np_ else '',ndef,nc,' '.join(dcl),lp.replace('@',b1+it+SZ+' '.join(dd)+' '+e_),' '.join(ds),'return tot;' if rt else '')
    fn=fn.replace('N ',nt+' ').replace('N)',nt+')').replace('N;',nt+';').replace(' B;',' %s;'%b).replace(' B :',' %s :'%b)
    call='mk(&l->d, %s, x, y, e, h, g%s)'%('t' if 'tt' not in tp else '(u32)t',', t->n' if np_ else '')
    out=rc(['l->h30 = %s; l->w24 = 4096;'%call,'l->w24 = 4096; l->h30 = %s;'%call]) if rt else rc([call+'; l->h30 = l->d.tot; l->w24 = 4096;',call+'; l->w24 = 4096; l->h30 = l->d.tot;'])
    hb=HB
    if rc([0,1]): hb=hb.replace('u16 z2[5]; u64 d[256]','u16 z2[5]; volatile u64 d[256]')
    return hb+fn+'void f(R* t, L* l, u32 x, u32 y, u32 e, u16 h, u16 g) { fn_00bc80a0(l, 0, 256); l->ea = t->f0; l->h8 = (t->sz + 15) >> 4; %s }'%out
if __name__=='__main__':
  for _ in range(170): C('00b759a4','P1RP1Ljjjtt',gen())
  r=par('00b759a4',F['00b759a4'],90); print(sum(x[0]>900 for x in r)); s=open(r[0][2]).read(); print(s[s.index('static inline'):][:1500])
