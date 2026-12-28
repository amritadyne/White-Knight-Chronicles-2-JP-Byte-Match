import re,os
S=os.environ['S']
src=open(S+'/m62.py').read().replace("'h':lambda","""'r':lambda i:'K k%d(c->tag); %s = ar(k%d, %s); '%(i,X[i],i,n(i)),
's':lambda i:'%s = ar(K(c->tag), %s); '%(X[i],n(i)),
't':lambda i:'%s = av(K(c->tag), %s); '%(X[i],n(i)),
'u':lambda i:'K k%d(c->tag); %s = av(k%d, %s); '%(i,X[i],i,n(i)),
'v':lambda i:'const K k%d(c->tag); %s = fn_0002b9a0(k%d, %s, 0); '%(i,X[i],i,n(i)),
'w':lambda i:'K k%d = K(c->tag); %s = fn_0002b9a0(k%d, %s, 0); '%(i,X[i],i,n(i)),
'e':lambda i:'u32 n%d = %s; %s = fn_0002b9a0(K(c->tag), n%d, 0); '%(i,n(i),X[i],i),
'h':lambda""").replace("x=pre+","x=pre.replace('void set(','static void* ar(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); } static void* av(K k, u32 n) { return fn_0002b9a0(k, n, 0); } void set(',1)+").replace('[:14]','[:24]')
exec(src)
