import os,fam
src=open(os.environ['S']+'/li.py').read()
def g(a,types,args,body,stubs='',**k):
    fam._s3(a,types,f'{fam.rt(a)} fn_{a:08x}({args})',body.replace('IV','fn_00041b4c'),stubs,**k)
exec(src.replace('go1(','GG('),{'GG':g,'__name__':'x'})
