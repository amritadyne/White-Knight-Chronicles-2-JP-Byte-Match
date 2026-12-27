import os,bat,itertools
S=os.environ['S']; O=[];a='00a6a4e0'
for cast,ty,fp,ret in itertools.product(['(u32)p->n','(int)p->n','p->n','(u32)(int)p->n'],['signed char','char','s8'],['int, void*, void*, void*, u32, int','int, void*, void*, void*, void*, int','int, void*, void*, void*, int, int'],['p, p, p->d','(void*)p, (void*)p, (void*)&p->d']):
    c='(void*)'+cast if 'void*, void*, void*, void*' in fp else cast
    s='struct M { char h[24]; char d[180]; %s n; };\nstruct Vt { u32 z[14]; u32 f; };\nextern Vt g_x;\nint f(int a, int b, int c, M* p) { ((void (*)(%s))g_x.f)(a, %s, %s, 0); return 208; }\n// as ._Z1fiiiP1M %s\n'%(ty,fp,ret,c,a); O.append(s)
r=[]
for i in range(0,len(O),40): x,D=bat.score(a,O[i:i+40]); r+=x
print(r); k=min(range(len(r)),key=lambda i:r[i]); print(O[k],getattr(bat.comp,'err','')[:200]); x,D=bat.score(a,[O[k]]); bat.show(a,D[0],900) if x[0] else 0
