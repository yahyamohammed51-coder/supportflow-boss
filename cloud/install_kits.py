import json, pathlib, subprocess, os, sys
ROOT=pathlib.Path(__file__).resolve().parent
for role in json.loads((ROOT/'config/agents.json').read_text()):
    dest=ROOT/'employees'/role['id']
    if (dest/'.installed.json').is_file():
        print('Already installed:', role['id']); continue
    print('Installing',role['id'],role['kit'],flush=True)
    # Official installer; no simulated installation markers.
    cmd=['npx','--yes','ai-employees','hire',role['kit'],'--to',str(dest)]
    r=subprocess.run(cmd,shell=(os.name=='nt'))
    if r.returncode or not (dest/'.installed.json').is_file():
        sys.exit('Installation not verified for '+role['id']+'. Check npm output and upstream docs.')
print('Eight official kit installation markers found.')
