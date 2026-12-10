import os
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(o,exist_ok=True);open(o+'/entry.txt','w').write("I wrote 10,000 lines today. Zero tests. All of them are in prod.")
