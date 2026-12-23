import re,glob,sys
d,pat,n0,n1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
for p in sys.argv[5:]:
    t=open(glob.glob(d+'/*.cpp.'+p+'*')[0]).read(); print('==',p); X=[re.sub(r'\s+',' ',x) for x in re.split(r'\n\n+',t)]
    i=next((i for i,x in enumerate(X) if re.search(pat,x) and 'call_insn' in x),0)
    for x in X[i+n0:i+n1]: print(re.sub(r' \((insn_list|expr_list|nil).*','',x)[:200])
