from h30 import *
T={}
body0=y[y.index('void fn_00e896cc'):]; hd=y[:y.index('void fn_00e896cc')]+pre
b1=re.search(r'    v4 = .*?a0->f_50 = .*?;\n',body0,re.S).group(); b2=re.search(r'    v13 = .*?a0->f_80 = .*?;\n',body0,re.S).group()
print(b1)
for on in (one,'g_one'):
  for mk in ('g_m3','g_masks.m[0]'):
    for form in range(6):
        def blk(p,d,s):
            q=f'((vec*)(&a0->{p}))[0]'
            f=[f'{{ vector float w = vec_add({q}, l.f_10); vector unsigned int m = {mk}; {q} = w; vector float s = vec_sel(a0->{s}, {on}, m); vector float r = vec_re(s); a0->{d} = vec_add(w, vec_madd(vec_nmsub(r, s, {on}), r, r)); }}',
               f'{{ vector unsigned int m = {mk}; {q} = vec_add({q}, l.f_10); vector float s = vec_sel(a0->{s}, {on}, m); vector float r = vec_re(s); a0->{d} = vec_add({q}, vec_madd(vec_nmsub(r, s, {on}), r, r)); }}',
               f'{{ {q} = vec_add({q}, l.f_10); vector float s = a0->{s}; vector unsigned int m = {mk}; s = vec_sel(s, {on}, m); vector float r = vec_re(s); a0->{d} = vec_add({q}, vec_madd(vec_nmsub(r, s, {on}), r, r)); }}',
               f'{{ {q} = vec_add({q}, l.f_10); vector unsigned int m = {mk}; vector float o = {on}; vector float s = vec_sel(a0->{s}, o, m); vector float r = vec_re(s); a0->{d} = vec_add({q}, vec_madd(vec_nmsub(r, s, o), r, r)); }}',
               f'{{ {q} = vec_add({q}, l.f_10); vector float s = vec_or(vec_andc(a0->{s}, (vector float){mk}), vec_and({on}, (vector float){mk})); vector float r = vec_re(s); a0->{d} = vec_add({q}, vec_madd(vec_nmsub(r, s, {on}), r, r)); }}',
               f'{{ {q} = vec_add({q}, l.f_10); vector float s = vec_sel({on}, a0->{s}, vec_nor({mk}, {mk})); vector float r = vec_re(s); a0->{d} = vec_add({q}, vec_madd(vec_nmsub(r, s, {on}), r, r)); }}'][form]
            return '    '+f+'\n'
        T[f'{on[:5]} {mk} {form}']=hd+body0.replace(b1,blk('f_40','f_50','f_60')).replace(b2,blk('f_70','f_80','f_90'))
print('!=='); go(a,T,6)
