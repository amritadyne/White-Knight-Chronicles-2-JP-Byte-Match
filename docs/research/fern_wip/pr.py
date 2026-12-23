import fam
def t(a,reps):
    s=open(f'build/try/ke/{a:08x}.cpp').read(); T={'0base':s}
    for n,rs in reps.items():
        u=s
        for x,y in rs:
            assert x in u,(n,x); u=u.replace(x,y)
        T[n]=u
    fam.sv(a,T,12)
t(0x479cc8,{'ok*':[('int ok;','void* ok;')],'n*':[('void* heap; int n;','void* heap; void* n;')],'both':[('int ok;','void* ok;'),('void* heap; int n;','void* heap; void* n;')]})
s=open('build/try/ke/00495dd4.cpp').read()
t(0x495dd4,{'heap int':[('if (!M->heap)','if (!*(int*)&M->heap)')],'h int':[('if (!h)','if (!(u32)h)')],'2':[('if (!M->heap)','if (!*(int*)&M->heap)'),('void* h = fn_0037a39c(M->heap, 0)','u32 h = (u32)fn_0037a39c(M->heap, 0)'),('fn_00031c3c(h','fn_00031c3c((void*)h')]})
t(0x475b50,{'swap':[('r->n++; s->d = 0;','s->d = 0; r->n++;')]})
