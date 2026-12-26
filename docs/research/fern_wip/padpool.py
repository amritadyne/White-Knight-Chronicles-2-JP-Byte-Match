import pickle,os,sys,pad
S=os.environ['S']; st=pickle.load(open(S+'/auto.pkl','rb'))
for a,v in sorted(st.items(),key=lambda x:x[1]['pool'][0][0]):
    if v['pool'][0][0]>4 or a=='00b89b98' or int(a,16)<0xa1ff20 or os.path.exists(S+'/hkok/%s.cpp'%a): continue
    try: pad.solve(a,v['pool'][0][1],ks=range(0,40),kinds=('d',))
    except Exception as e: print(a,repr(e)[:100])
