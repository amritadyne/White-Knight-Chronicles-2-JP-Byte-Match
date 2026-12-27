import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s7.py').read(); exec(t[:t.index("BQ0=BQ")])
t=open(S+'/u2/s6.py').read()
i=t.index("H=E0+'struct Rs {"); j=t.index("E('00a93b0c'"); exec(t[i:j]); HR=H
k=t.index("H+=stub('Rs*','stub_00a93b0c'"); l=t.index("E('00a967a8'"); exec(t[k:l]); HRS=H
BA=__import__("bat")
_t=open(S+'/u2/p1.py').read(); exec(_t[_t.index("SN='typedef"):_t.index("F='\"d:")])
VA='typedef __builtin_va_list va_list; extern "C" int vsprintf(char*, const char*, va_list);\n'
