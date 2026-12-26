import pickle,os,bat,re
S=os.environ['S']; st=pickle.load(open(S+'/auto.pkl','rb'))
o=bat.dump
def d(f,*a):
    t=o(f,*a); print(re.findall(r'<(\S+)>:\n',t)[:8]); return t
bat.dump=d
for a in ('00b309f0','00b76a1c','00b5eb54'): bat.comp([(0,st[a]['pool'][0][1])],['-O3'])
print(st['00b309f0']['pool'][0][1][-300:])
