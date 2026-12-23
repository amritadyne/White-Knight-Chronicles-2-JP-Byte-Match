# showv.py OUT FORMFILE FUNC ADDR...: original vs best variant recorded in OUT
import sys
A=sys.argv[:]; sys.argv=[A[0]]
exec(open('/tmp/claude-0/s/551377546439/scratchpad/show.py').read().split("for s in sys.argv")[0])
P.__dict__['lift_mod']=lift
for f in A[2].split(','):
    if f!='-': exec(open(f).read(),P.__dict__)
FORM=eval(A[3],P.__dict__)
import inspect
NA=len(inspect.signature(FORM).parameters)
best={l.split()[0]:int(re.search(r'#(\d+)',l).group(1)) for l in open(A[1])}
for s in A[4:]:
    a=int(s,16); d,c,k=lifted(a); fs=FORM(d,c) if NA==2 else FORM(d,c,k); i=best.get(s,1)-1
    x=fs[i]; kk=x[2] if len(x)>2 else k
    print('=====',s); print('\n'.join(q for q in x[0] if q not in d and len(q)<300)); print(x[1])
    res=P.compile_texts({'t':file_text([],kk,[(a,x[0],x[1])])},{'t':P.flags_at(a)})['t']; y=[]
    if isinstance(res,str): print(res[-300:])
    else:
        open('build/try/show.o','wb').write(res)
        t=objdump(['-dr','build/try/show.o']); m=re.search(rf'^[0-9a-f]+ <\.fn_{s}>:\n(.*?)(?:\n\n|\Z)',t,re.S|re.M)
        y=[z[1].split('#')[0].strip() for z in instructions(m.group(1))] if m else []
    xx=dis(a)
    for i in range(max(len(xx),len(y))): print('  %-34s| %s'%(xx[i] if i<len(xx) else '', re.sub(r'<\.?fn_.*?>','',y[i]) if i<len(y) else ''))
