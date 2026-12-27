import os,bat,itertools
S=os.environ['S']; O=[];a='00a6a4e0'
H='struct D { char d[180]; signed char n; };\nstruct M { char h[24]; D d; };\nstruct M1 { char h[24]; char d[180]; signed char n; };\nstruct Vt { u32 z[14]; u32 f; };\nstruct Vf { u32 z[14]; void (*f)(int, void*, void*, void*, u32, int); };\nstruct Vp { u32 z[14]; void (*f)(int, void*, void*, void*, int, void*); };\nextern Vt g_x; extern Vf g_y; extern Vp g_z; extern Vf* g_p;\n'
B=['g_y.f(a, p, p, &p->d, (u32)p->d.n, 0);','D* d = &p->d; g_y.f(a, p, p, d, (u32)d->n, 0);','u32 n = p->d.n; g_y.f(a, p, p, &p->d, n, 0);','int n = p->d.n; g_y.f(a, p, p, &p->d, (u32)n, 0);','s8 n = p->d.n; g_y.f(a, p, p, &p->d, n, 0);','g_y.f(a, p, p, (char*)p + 24, (u32)*((s8*)p + 204), 0);','g_y.f(a, p, p, &p->d, ((M1*)p)->n, 0);','g_y.f(a, (void*)(u32)p, (void*)(u32)p, (void*)((u32)p + 24), (u32)p->d.n, 0);','g_z.f(a, p, p, &p->d, p->d.n, 0);','g_y.f(a, p, p, &p->d, (u32)(int)(s8)*(u8*)&p->d.n, 0);']
P=[('M* p','P1M',''),('u32 q','j','M* p = (M*)q; '),('void* q','Pv','M* p = (M*)q; '),('char* q','Pc','M* p = (M*)q; ')]
for b,(pt,m,pre),r in itertools.product(B,P,['return 208;','return sizeof(M);']):
    O.append(H.replace('int, void*);','int, void*);')+'int f(int a, int b, int c, %s) { %s%s %s }\n// as ._Z1fiii%s %s\n'%(pt,pre,b,r,m,a))
r=[]
for i in range(0,len(O),40): x,D=bat.score(a,O[i:i+40]); r+=x
print(r); k=min(range(len(r)),key=lambda i:r[i]); print(O[k][-250:],getattr(bat.comp,'err','')[:200]); x,D=bat.score(a,[O[k]]); bat.show(a,D[0],900) if x[0] else 0
