import bat,os,sys,glob,re
S=os.environ['S']; FL=os.environ.get('FL','-O2').split()
for a in sys.argv[1:]:
  c=sorted(glob.glob(S+'/tym/p*_%s.cpp'%a),key=lambda p:int(re.search(r'/p(\d+)_',p)[1]))
  s=open(c[0]).read(); r,D=bat.score(a,[s],fl=FL+['-fpermissive']); print('=====',a,r,c[0]); bat.show(a,D[0],int(os.environ.get('W','900'))); print(s[-int(os.environ.get('Z','700')):])
