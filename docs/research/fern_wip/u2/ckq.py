import sys,bat,os,re,glob
from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];H={x:open(S+'/inc/'+x).read() for x in os.listdir(S+'/inc')}
def g(t):
    i,f=t; s=open(f).read(); a=re.search(r'_(00[0-9a-f]{6})',f)[1]; fl=(re.search(r'// flags: (.*)',s) or [0,'-O2'])[1].split()
    for x in H: s=s.replace('#include "%s"'%x,H[x])
    if 'fn_'+a in s and not re.search(r'(elem_|E_)'+a,s): n='fn_'+a
    elif 'insert_n' in s: n='8insert_nE'
    else: n='fn_'+a
    try: r=compf(n,i,s,fl)
    except Exception as e: return a,'?'
    return a,bat.sc(bat.target(a),r[1]) if r!='x' else ERR[-1][-200:]
for x in ThreadPool(3).map(g,list(enumerate(sys.argv[1:]))): print(x)
