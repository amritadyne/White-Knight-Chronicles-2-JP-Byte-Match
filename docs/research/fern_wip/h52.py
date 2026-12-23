from h33 import *
t=open('build/try/ke/w7.cpp').read()
zz=re.search(r'\{ (v->x.*?) return',t)[1]; s=re.search(r'return; \} (.*) \}\n\}',t)[1]; hd=t[:t.index('void fn_00410238')]
T={}
for sg in ('void F(A* a, u32 i, V2* v)','void F(A* a, int i, V2* v)','float F(A* a, u32 i, V2* v, float f)'):
    r='return f;' if 'float f' in sg else ''
    for k,b in {'a':'if (!a->q || (u32)i > 3) { %s } else { %s } %s'%(zz,s,r),'b':'if (!a->q || (u32)i > 3) { %s %s } else { %s } %s'%(zz,r or 'return;',s,r),'c':'if (a->q && (u32)i <= 3) { %s %s } %s %s'%(s,r or 'return;',zz,r),'d':'if (a->q && (u32)i <= 3) { %s } else { %s } %s'%(s,zz,r),
      'e':'switch (a->q ? i : 4) { case 0: case 1: case 2: case 3: %s break; default: %s } %s'%(s,zz,r)}.items():
        T[sg[:1]+sg[8:15].split(',')[-1]+k+('i' if 'int i' in sg else '')]=hd+sg.replace('F(','fn_00410238(')+' { '+b+' }\n}\n'
go(0x410238,T,20)
