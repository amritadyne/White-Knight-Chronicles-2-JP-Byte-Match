import pickle,os,bat
S=os.environ['S']; st=pickle.load(open(S+'/auto.pkl','rb'))
for a in ('00b0d338','00b24f4c','00b07488','00b309f0','00b76a1c','00b5eb54','00b5ed70'):
    s=st[a]['pool'][0][1]; D=bat.comp([(0,s)],['-O3']); print(a,bat.sc(bat.target(a),D[0]) if 0 in D else D.keys())
