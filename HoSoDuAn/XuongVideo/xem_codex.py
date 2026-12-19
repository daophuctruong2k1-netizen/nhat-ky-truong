# Doc nhat ky Codex tren may: anh Truong giao gi cho Codex.
#   python xem_codex.py              -> liet ke 15 phien gan nhat
#   python xem_codex.py <tu khoa>    -> in moi tin nhan cua anh trong phien khop tu khoa
import json, io, sys, glob, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
G = os.path.expanduser(r'~\.codex')

def phien():
    r = []
    p = os.path.join(G, 'session_index.jsonl')
    for ln in open(p, encoding='utf-8', errors='replace'):
        ln = ln.strip()
        if ln:
            try: r.append(json.loads(ln))
            except Exception: pass
    r.sort(key=lambda x: x.get('updated_at', ''), reverse=True)
    return r

def tin_cua_anh(sid):
    f = glob.glob(os.path.join(G, 'sessions', '**', '*%s*.jsonl' % sid), recursive=True)
    if not f: return []
    out = []
    for ln in open(f[0], encoding='utf-8', errors='replace'):
        try: o = json.loads(ln)
        except Exception: continue
        p = o.get('payload', {})
        if p.get('role') != 'user': continue
        for c in p.get('content', []):
            t = (c.get('text') or '').strip()
            if t and not t.startswith('<environment_context'):
                out.append((o.get('timestamp', '')[:19], t))
    return out

if len(sys.argv) < 2:
    for r in phien()[:15]:
        print(r.get('updated_at', '')[:19], '|', (r.get('thread_name') or '(khong ten)')[:60], '|', r['id'][:8])
else:
    k = sys.argv[1].lower()
    for r in phien():
        if k in (r.get('thread_name') or '').lower():
            print('=== %s  (%s)' % (r.get('thread_name'), r.get('updated_at', '')[:19]))
            for ts, t in tin_cua_anh(r['id']):
                print(' ', ts, '>', t[:300].replace('\n', ' '))
            print()
