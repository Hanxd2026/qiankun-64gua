import json, time, urllib.request, urllib.error, os, shutil, sys

WS = r'C:\Users\lenovo\Documents\deepseek-harness\default-workspace\_scratch-imgdemo'
API = 'http://127.0.0.1:8188'

def post(path, payload):
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(API + path, data=data, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))

def get(path):
    with urllib.request.urlopen(API + path, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))

wf_path = os.path.join(WS, 't2i_workflow.json')
wf = json.load(open(wf_path, encoding='utf-8'))

t0 = time.time()
try:
    resp = post('/prompt', {'prompt': wf, 'client_id': 'dsh-smoketest'})
except urllib.error.HTTPError as e:
    print('HTTP ERROR', e.code)
    print(e.read().decode('utf-8', 'replace')[:4000])
    sys.exit(1)

pid = resp.get('prompt_id')
print('queued prompt_id =', pid, '| node_errors =', json.dumps(resp.get('node_errors', {}))[:500])

# poll history
deadline = time.time() + 900
status = None
while time.time() < deadline:
    time.sleep(5)
    h = get('/history/' + pid)
    if pid in h:
        rec = h[pid]
        status = rec.get('status', {})
        print('elapsed %.0fs status=%s' % (time.time() - t0, status.get('status_str')))
        if status.get('completed') or status.get('status_str') in ('error', 'success'):
            break
    else:
        q = get('/queue')
        print('elapsed %.0fs still running... queue_running=%d queue_pending=%d'
              % (time.time() - t0, len(q.get('queue_running', [])), len(q.get('queue_pending', []))))

print('=== final status ===')
print(json.dumps(status, ensure_ascii=False)[:3000])

h = get('/history/' + pid)
outs = []
for nid, out in h[pid].get('outputs', {}).items():
    for img in out.get('images', []):
        outs.append(img)
print('=== outputs ===')
for im in outs:
    src = os.path.join(WS, 'out', im.get('subfolder', ''), im['filename'])
    print(' ', src, os.path.getsize(src) if os.path.exists(src) else 'MISSING')
    if os.path.exists(src):
        dst = os.path.join(WS, 'result.png')
        shutil.copyfile(src, dst)
        print('  -> copied to', dst)
print('done in %.0fs' % (time.time() - t0))
