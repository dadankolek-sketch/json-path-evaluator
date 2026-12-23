from json import*
import os
a=os.environ.get("MAKEFUN_INPUT_DIR")
b=os.environ.get("MAKEFUN_OUTPUT_DIR")
c,=os.listdir(a)
n,*t=open(a+"/"+c)
o=open(b+"/"+c[:-2]+"out","w")
for w in map(loads,t):
 try:
  for i in n[:-1].split("."):w=w[i]
 except:w=None
 print(dumps(w,ensure_ascii=0,separators=",:"),file=o)