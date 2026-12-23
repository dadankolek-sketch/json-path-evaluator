import json,os
g=os.getenv
s,d=[g(f"MAKEFUN_{x}_DIR")or"/"+x.lower()for x in("INPUT","OUTPUT")]
n=os.listdir(s)[0]
R=open(f"{s}/{n}","rb").read().decode().split("\n")
k=R[0].split(".")
f=open(f"{d}/{n[:-2]}out","w",encoding="utf8")
for l in R[1:-1]:
 v=json.loads(l)
 try:
  for q in k:v=v[q]
 except:v=None
 print(json.dumps(v,ensure_ascii=0,separators=",:"),file=f)
