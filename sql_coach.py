import json,sys,urllib.request
sql=open(sys.argv[1],encoding="utf-8").read()
prompt="Explain this SQL, assumptions, possible performance issues, and safer alternatives. Do not claim execution-plan facts.\n\n"+sql
data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False}).encode()
r=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(r,timeout=120) as x:print(json.loads(x.read())["response"])