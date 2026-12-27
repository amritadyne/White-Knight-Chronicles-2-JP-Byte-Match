import bat,os,sys
S=os.environ['S']; FL=os.environ.get('FL','-O2').split()
for a in sys.argv[1:]:
  s=open(S+'/best/%s.cpp'%a).read(); r,D=bat.score(a,[s],fl=FL); print('=====',a,r); bat.show(a,D[0],int(os.environ.get('W','500'))); print(s[s.index('\n')+1:][-int(os.environ.get('Z','900')):])
