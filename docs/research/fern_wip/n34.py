import os,swd
S=os.environ['S']; s=open(S+'/c9i.cpp').read()
b=['-O3','-fno-strict-aliasing','-fno-exceptions']
for x in ([],['-fno-schedule-insns'],['-fno-schedule-insns2'],['-fno-schedule-insns','-fno-schedule-insns2'],['-fno-gcse'],['-fno-tree-pre'],['-fno-ivopts'],['-fno-tree-loop-im'],['-fno-move-loop-invariants'],['-fno-regmove'],['-fno-peephole2'],['-fno-branch-count-reg']):
    q=swd.compf('fn_00c9d710',1,s,b+x)
    if q=='x': print(x,'x'); continue
    I=q[1]; k=[i for i,y in enumerate(I) if y.startswith('mtctr r0') and i>120]
    k=[i for i in k if any(z.startswith('mulld') for z in I[i:i+12])]
    print(x,' ; '.join(I[k[0]-9:k[0]+5]) if k else '-')
