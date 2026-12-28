import sys,io,os,re; S=os.environ['S']; exec(open(S+'/if8.py').read().split('V={}')[0])
import gmk
PK='Az<Fv> P(n); Az<float> K(n);'; 
def T(n,x,bd,pre=''):
  s=x[:x.index('void wfit(')]+pre+head+bd+' }\n'+x[x.index('// as .'):]
  try: O=O_(s); q=dict((m[1],m[2]) for l in O for m in [re.match(r'addi r(4|5|0|9|10),r1,(\d+)',l)] if m); print(n,cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),'P%s K%s Q%s nn%s U%s'%tuple(q.get(k) for k in ('4','5','0','9','10')))
  except Exception as e: print(n,'ERR')
  return s
G='fit(n - 1, P, K, 0, p, tol, nn, U, Q);'
D=PK+mid+'Az<Fv> Q; Az<float> U; int nn; '+G+tail
T('base',b,D)
x=b.replace('void fit(','template <class T> struct Ac : Az<T> { Ac(const Az<T>& o) : Az<T>(o) {} };\nvoid fit(').replace('Az<float> K, int z','Ac<float> K, int z'); T('Ac param',x,D.replace('P, K,','P, Ac<float>(K),'))
x2=b.replace('void fit(','template <class T> struct Ad : Az<T> { Ad() {} };\nvoid fit('); T('Ad QU',x2,D.replace('Az<Fv> Q; Az<float> U;','Ad<Fv> Q; Ad<float> U;')); T('Ad Q',x2,D.replace('Az<Fv> Q;','Ad<Fv> Q;')); T('Ad U',x2,D.replace('Az<float> U;','Ad<float> U;'))
x3=b.replace('void fit(','template <class T> struct Ae : Az<T> { Ae(int k) : Az<T>(k) {} };\nvoid fit('); T('Ae P',x3,D.replace('Az<Fv> P','Ae<Fv> P')); T('Ae K',x3,D.replace('Az<float> K(','Ae<float> K('))
T('nn first',b,'int nn; '+D.replace('int nn;','')); T('nnarr',b,D.replace('int nn;','int nn_[1]; int& nn = nn_[0];')); T('split nk',b,D.replace('fit(n - 1','const int m_ = n - 1; fit(m_'))
T('ret',b.replace('void fit(','int fit('),D); T('KP',b,D.replace(PK,'Az<Fv> P(n); Az<float> K(n); Az<float>& K_ = K;').replace('P, K,','P, K_,'))
T('try blk',b,PK+'{ '+mid+' } Az<Fv> Q; Az<float> U; int nn; { '+G+' } { '+tail+' }')
T('extra tmp',b.replace('Az<float> K, int z','Az<float> K, int z'),D.replace('Az<Fv> Q;','{ Az<Fv> z_; } Az<Fv> Q;'))
T('kk',b,D.replace('Az<float> K(n);','const Az<float> K(n);').replace('K[i] = ','K.d[i] = '))
print('target',[l for l in gmk.TG if re.match(r'addi r(4|5|0|9|10),r1',l)][:5])
