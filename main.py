import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
i=[f for f in os.listdir('/input')if f.endswith('.in')][0]
n,m,h,g=json.load(open('/input/'+i)).values()
q={w.lower()for w in W(g)if len(w)>2}
r=[];c=''
for x in h:
 if x[:6]=='user: ':
  t=x[6:]
  if any(w.lower()in q for w in W(t)):
   for y in N(t):
    if y not in r:r.append(y)
 elif x[:11]=='companion: ':c=x[11:]
s=n+', '+M[m]+' '+' '.join(r+['tell','me','more'])
if len(s)>400:s=n+', '+M[m]+' '+' '.join(r)
if c and[w.lower()for w in W(s)]==[w.lower()for w in W(c)]:s+=' again'
e=[];u=''
for y in N(g):
 if len(u)+len(y)>99:e+=[u];u=y
 else:u=(u+' '+y).strip()
if u:e+=[u]
print(json.dumps({'reply':s,'remember':e}),file=open('/output/'+i[:-3]+'.out','w'))
