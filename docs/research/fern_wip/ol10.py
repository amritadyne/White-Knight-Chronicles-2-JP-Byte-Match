from ol import *
import re
for a,src,b0 in (('00bd2bb4','ol9.cpp','00bd041c'),('00bd3268','ol7_00bd1a2c.cpp','00bd1a2c')):
    T=bat.target(a); s=open(S+'/'+src).read(); i=s.index('extern "C" '); hd,fn=s[:i],s[i:]; 
    m=re.match(r'extern "C" (\w+) fn_\w+\(L\* l, I\* p, I\* x\) (\{.*\})',fn,re.S); rt,body=m[1],m[2]
    X={'mem':('struct D { L l; };\n','D* d','L* l = &d->l; '),'der':('struct D : L { };\n','D* d','L* l = d; '),
       'cast':('struct D { void* v; };\n','D* d','L* l = (L*)d; '),'void':('','void* d','L* l = (L*)d; ')}
    V=[]
    for k,(pre,par,cv) in X.items():
        V.append((k+'0',hd+pre+'extern "C" %s fn_%s(%s, I* p, I* x) '%(rt,a,par)+body.replace('{','{ '+cv,1)))
        V.append((k+'1',hd+pre+'static inline %s in1(L* l, I* p, I* x) '%rt+body+'\nextern "C" %s fn_%s(%s, I* p, I* x) { %sreturn in1(l, p, x); }'%(rt,a,par,cv)))
        for r2 in ('int','bool'):
            V.append((k+'t'+r2,hd+pre+'static inline %s in1(L* l, I* p, I* x) '%r2+body+'\nextern "C" int fn_%s(%s, I* p, I* x) { %sif (in1(l, p, x)) return 1; return 0; }'%(a,par,cv)))
        # body uses d for some calls
        for w in range(1,16):
            c=[0]
            def rp(mm):
                c[0]+=1; return 'D_(d)->' if (w>>(c[0]-1))&1 else 'l->'
            b2=re.sub(r'l->',rp,body)
            V.append((k+'w%d'%w,hd+pre+'static inline L* D_(%s) { %s return l; }\n'%(par,cv)+'extern "C" %s fn_%s(%s, I* p, I* x) '%(rt,a,par)+b2.replace('{','{ '+cv,1)))
    def f(t):
        r=compf('fn_'+a,t[0],t[1][1],['-O2']); return (bat.sc(T,r[1]),t[1][0],len(T),len(r[1]),t[1][1]) if r!='x' else (9999,t[1][0],0,0,'')
    R=sorted(ThreadPool(4).map(f,list(enumerate(V)))); print(a,[x[:4] for x in R[:6]],[e[-200:] for e in ERR[:1]]); open(S+'/ol10_%s.cpp'%a,'w').write(R[0][4]); print(body)
