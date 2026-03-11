#!/usr/bin/env python3
"""jsonset - Set values in JSON files. Zero deps."""
import sys,json
def set_path(data,path,value):
    keys=path.split('.');obj=data
    for k in keys[:-1]:
        if k not in obj:obj[k]={}
        obj=obj[k]
    try:value=json.loads(value)
    except:pass
    obj[keys[-1]]=value
    return data
def main():
    if len(sys.argv)<3:print('Usage: jsonset.py <file> <path=value>...');sys.exit(1)
    fn=sys.argv[1]
    data=json.load(open(fn)) if fn!='-' else json.load(sys.stdin)
    for arg in sys.argv[2:]:
        path,_,val=arg.partition('=')
        set_path(data,path,val)
    print(json.dumps(data,indent=2))
if __name__=='__main__':main()
