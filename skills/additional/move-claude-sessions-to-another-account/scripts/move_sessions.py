#!/usr/bin/env python3
"""Move running Claude Code sessions on this Linux host from one signed-in account to another and resume them.

An account is a Claude Code configuration folder (CLAUDE_CONFIG_DIR). MAIL below may be the sign-in email, its part before
the @, or the folder itself. Folders are found in ~/.claude, ~/.claude-*, ~/.claude-accounts/* and Orca's profiles; set
CLAUDE_PROFILES to a colon-separated list of patterns for another layout.

profiles                                  accounts on this host, live sessions on each
snapshot --from MAIL [--note TEXT] [--remote-control]
                                          read-only: writes plan.json and handoff.md into a new run folder
prep --to MAIL [--share NAME] [--scripts DIR] [--keep-settings]
                                          settings, folder trust and links of the new account; backs up what it changes
move (--all | ID...) [--dry-run] [--cwd ID=PATH]
                                          background sessions
chats [--dry-run] [TMUX...]               tmux conversations, up to the approval screen
approve [--minutes N]                     collects the approval screens in tmux session "approve"; the user presses Enter
title [ID|TMUX...]                        after approval: reopens what lost its name or Remote Control and tells it to go on
check                                     what is missing, unnamed, failing or waiting; writes mapping.md and links.md
messages [--hours N]                      messages between sessions that no session received
say ID FILE                               types the text of FILE into a background session as user input

Every command after snapshot works on the newest run folder in ~/.local/state/move-claude-sessions; --run DIR picks another."""
import argparse,collections,glob,json,os,re,shlex,shutil,signal,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
X=os.path.expanduser; RUNS=X('~/.local/state/move-claude-sessions/'); MAIN=X('~/.claude'); ORCA=X('~/.config/orca/claude-profiles/')
CL=shutil.which('claude') or X('~/.local/bin/claude'); ASSETS=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
PATTERNS=os.environ.get('CLAUDE_PROFILES') or ':'.join([MAIN,MAIN+'-*',MAIN+'-accounts/*',ORCA+'*/home'])
SHARED=('skills','rules','agents','commands','hooks','plugins')
DIALOG=re.compile('belongs to another account|external imports|Copy this session to')
when=lambda t,f='%m-%d %H:%M':time.strftime(f,time.localtime(t))
ansi=lambda s:' '.join(re.sub(r'\x1b\[[0-9;]*m','',s).split())
def load(p,d=None):
    try: return json.load(open(p))
    except (OSError,ValueError): return d
def die(m): sys.exit('ERROR '+m)
def config(p): return X('~/.claude.json') if p==MAIN else p+'/.claude.json'
def proc_env(pid):
    try: return dict(z.split('=',1) for z in open(f'/proc/{pid}/environ').read().split('\0') if '=' in z)
    except OSError: return {}
def env(p,extra=None,path=None):
    """The default folder must be used without CLAUDE_CONFIG_DIR: with it, Claude Code looks for .claude.json in another place."""
    e={k:v for k,v in os.environ.items() if not k.startswith('CLAUDE')}; e['PATH']=os.path.dirname(CL)+':'+(path or e.get('PATH',''))
    if p!=MAIN: e['CLAUDE_CONFIG_DIR']=p
    e.update(extra or {}); return e
def claude(p,*a,extra=None,cwd=None,t=120,path=None): return subprocess.run([CL,*a],env=env(p,extra,path),cwd=cwd,capture_output=True,text=True,stdin=subprocess.DEVNULL,timeout=t)
def tmux(*a): return subprocess.run(['tmux',*a],capture_output=True,text=True).stdout
def alive(pid):
    try: os.kill(pid,0); return True
    except (ProcessLookupError,TypeError): return False
def wait(f,n=40,s=.5):
    for _ in range(n):
        r=f()
        if r: return r
        time.sleep(s)
def profiles():
    d=[x.rstrip('/') for g in PATTERNS.split(':') for x in sorted(glob.glob(X(g))) if os.path.isdir(x)]
    return {p:m for p in dict.fromkeys(d) if (m:=(load(config(p),{}).get('oauthAccount') or {}).get('emailAddress'))}
def pick(mail):
    P=profiles(); q=os.path.abspath(X(mail)); m=[q] if q in P else [p for p,e in P.items() if e==mail or e.split('@')[0]==mail]
    return m[0] if len(m)==1 else die(f'{len(m)} folders for {mail}; signed in here: {P}')
def registry(p):
    r=[s for f in glob.glob(p+'/sessions/*.json') if (s:=load(f)) and alive(s.get('pid'))]
    return {s.get('jobId') or s['sessionId'][:8]:s for s in r}
def agents(p):
    r=claude(p,'agents','--json','--all',t=60)
    try: return [x for x in json.loads(r.stdout) if x.get('kind')=='background']
    except ValueError: die('claude agents: '+ansi(r.stdout+r.stderr)[-300:])
def job(p,i): return load(f'{p}/jobs/{i}/state.json') or die(f'no job {i} in {p}')
def transcripts(sid='*'):
    return {os.path.realpath(f):f for p in profiles() for f in glob.glob(f'{p}/projects/*/{sid}.jsonl')}
def transcript(sid): return max(transcripts(sid),key=os.path.getmtime,default=None)
def bring(p,sid):
    """Accounts may keep separate conversation folders. Copy this conversation, never replace a newer copy."""
    f=transcript(sid); q=f"{p['to']}/projects/{os.path.basename(os.path.dirname(f))}/{sid}.jsonl"
    if os.path.realpath(q)==os.path.realpath(f): return
    os.makedirs(os.path.dirname(q),exist_ok=True); shutil.copy2(f,q)
    if os.path.isdir(f[:-6]): shutil.copytree(f[:-6],q[:-6],dirs_exist_ok=True)
def tail(sid,n=400000):
    f=transcript(sid)
    if not f: return b''
    with open(f,'rb') as h: h.seek(max(0,os.path.getsize(f)-n)); return h.read()
def last(sid):
    t=re.findall(rb'"timestamp":"(20[^"]+)"',tail(sid)); return max(t).decode() if t else ''
def current(s):
    """A session that was moved or resumed before keeps its first ID in sessionId. The live conversation is resumeSessionId."""
    c=[x for x in dict.fromkeys([s.get('resumeSessionId'),s.get('sessionId')]) if x]; new=max(c,key=last)
    return new
def procs():
    r=collections.defaultdict(list); up=float(open('/proc/uptime').read().split()[0]); hz=os.sysconf('SC_CLK_TCK')
    for d in glob.glob('/proc/[0-9]*'):
        try: f=open(d+'/stat').read().rsplit(')',1)[1].split(); c=open(d+'/cmdline').read().replace('\0',' ').strip()
        except OSError: continue
        r[int(f[1])].append((int(d[6:]),up-int(f[19])/hz,c))
    return r
def running(pid,P,age=600):
    """Commands a session started that have run for at least `age` seconds: they may stop with the session."""
    out=[]; todo=[pid]
    while todo:
        for q,a,c in P.get(todo.pop(),[]):
            todo.append(q)
            if a>=age and c and not re.search(r'mcp|/claude( |$)|^claude |^sleep |^tail |snapshot-bash|bg-pty|--bg-|^/bin/bash -c |^head|^ugrep|^timeout ',c): out.append(f'{int(a/60)}m {ansi(c)[:110]}')
    return out
def timers(sid): return sorted({m.decode() for m in re.findall(rb'"name":"(CronCreate)"',tail(sid,3000000))})
def pane(pid):
    P={int(a):b for a,b in (l.split(' ',1) for l in tmux('list-panes','-a','-F','#{pane_pid} #{session_name}').splitlines())}
    while pid>1:
        if pid in P: return P[pid]
        try: pid=int(open(f'/proc/{pid}/stat').read().rsplit(')',1)[1].split()[1])
        except OSError: return None
def cmdline(pid): return [a for a in open(f'/proc/{pid}/cmdline').read().split('\0')][:-1]
def run_dir(a):
    d=a.run or max(glob.glob(RUNS+'2*'),default=None) or die('no run folder: start with snapshot'); return d.rstrip('/')+'/'
def plan(a):
    d=run_dir(a); p=load(d+'plan.json') or die('no plan.json in '+d); return d,p
def need_to(p): return p.get('to') or die('no target account yet: run prep --to MAIL')
def save(d,p): json.dump(p,open(d+'plan.json','w'),ensure_ascii=False,indent=1)
def moved(d): return {l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(d+'moved.tsv')} if os.path.exists(d+'moved.tsv') else {}
def note(d,f,*r):
    with open(d+f,'a') as h: h.write('\t'.join(map(str,r))+'\n')
def message(d,p,**k):
    s=open(ASSETS+'/notice.md').read()
    for a,b in dict(k,FROM=p['from_mail'],TO=p.get('to_mail',''),NOTE=p['note'],DATE=when(time.time(),'%Y-%m-%d %H:%M %Z'),MAP=d+'mapping.md',NEWHOME=p.get('to') or '').items(): s=s.replace('{'+a+'}',b)
    return s.strip()
def flags(old,drop=('--remote-control','--rc','--name','-n','--resume','-r','--session-id')):
    out=[]; k=0
    while k<len(old):
        if old[k] in drop: k+=1+(k+1<len(old) and not old[k+1].startswith('-')); continue
        out.append(old[k]); k+=1
    return out

def c_profiles(a):
    for p,m in profiles().items(): print(p,m,f'{len(registry(p))} live','Orca default' if p==orca_default() else '',sep='  ')
def orca_default():
    try: return open(ORCA+'selected-host').read().strip()
    except OSError: return None

def c_snapshot(a):
    p=pick(a.src); A=agents(p); R=registry(p); P=procs(); bg=[];rest=[];chats=[];other=[]
    for x in A:
        s=job(p,x['id']); sid=current(s); r=R.get(x['id'])
        e=dict(id=x['id'],name=s.get('name') or x.get('name') or x['id'],sid=sid,cwd=(r or x).get('cwd') or s['cwd'],rc=bool(a.rc or (r or {}).get('bridgeSessionId') or s.get('bridgeSessionId')),state=x.get('state'),status=x.get('status'),waiting=x.get('waitingFor'),last=last(sid))
        if not (r or x.get('status')): rest.append(e); continue
        e.update(running=running(r['pid'],P) if r else [],timers=timers(sid),waiting=e['waiting'] or (None if e['last'] else 'no conversation file: cannot be moved'),cwd_ok=os.path.isdir(e['cwd'])); bg.append(e)
    for s in R.values():
        if s.get('jobId'): continue
        c=cmdline(s['pid']); t=pane(s['pid']); e=dict(tmux=t,name=s.get('name') or t,sid=s['sessionId'],cwd=s['cwd'],pid=s['pid'],rc=bool(a.rc or s.get('bridgeSessionId')),status=s.get('status'),last=last(s['sessionId']))
        if '-p' in c or '--print' in c or not t: other.append(dict(e,why='headless -p' if '-p' in c or '--print' in c else 'not in tmux')); continue
        e.update(running=running(s['pid'],P),timers=timers(e['sid']),flags=chat_flags(c),env={k:v for k,v in proc_env(s['pid']).items() if k in('CLAUDE_CODE_SUBAGENT_MODEL','PATH')}); chats.append(e)
    d=RUNS+when(time.time(),'%Y-%m-%d-%H%M%S')+'/'; os.makedirs(d,exist_ok=True)
    if moved(d): die('this run folder already has moved sessions: '+d)
    q=dict(**{'from':p},from_mail=profiles()[p],note=a.note,at=time.time(),bg=bg,chats=chats,rest=rest,other=other); save(d,q); handoff(d,q)
    dup=[n for n,c in collections.Counter(e['name'] for e in bg+chats).items() if c>1]
    print(f"{d}handoff.md\nbackground {len(bg)}, tmux {len(chats)}, stopped {len(rest)}, cannot be moved {len(other)}; long-running commands in {sum(bool(e['running']) for e in bg+chats)}; missing folder {[e['id'] for e in bg if not e['cwd_ok']]}; same name twice {dup}")
def chat_flags(c):
    f=flags(c[1:]); out=[]; k=0; val=('--model','--effort','--fallback-model','--permission-mode','--settings','--mcp-config','--add-dir','--append-system-prompt','--agent','--plugin-dir')
    while k<len(f):
        if f[k] in val: out+=f[k:k+2]; k+=2; continue
        if f[k].startswith('--') and f[k]!='--fork-session': out.append(f[k])
        k+=1
    return out
def handoff(d,p):
    t=lambda e:when(time.mktime(time.strptime(e['last'][:19],'%Y-%m-%dT%H:%M:%S'))-time.timezone) if e['last'] else '?'
    c=lambda s:str(s or '').replace('|','/').replace('\n',' ')
    row=lambda e,i:f"| {i} | {c(e['name'])} | {c(e.get('status') or e.get('state'))} | {t(e)} | {c(e.get('waiting'))} | {c('; '.join(e.get('running',[])))} | {', '.join(e.get('timers',[]))} |"
    H=['| ID | Name | Status | Last activity | Waits for | Commands running for 10 minutes or more | Scheduled runs |','|---|---|---|---|---|---|---|']
    o=[f"# Sessions of {p['from_mail']} and how to continue them",'',f"As of {when(p['at'],'%Y-%m-%d %H:%M %Z')}. {p['note']}",'','## Order of work','',
       '1. Check with `profiles` that the new account is signed in on this host.',f'2. Take a new `snapshot`, since sessions may have started or ended, then `prep --to <account>`, one trial `move <ID>`, `move --all`, `chats`, `approve`, `title`, `check`. The record of this run is in `{d}`.',
       '3. `move --all` leaves out sessions with a command that has run for 10 minutes or more. Wait for it or decide that it may stop, then move the session by ID.','',f"## Background sessions to move: {len(p['bg'])}",'',*H,*[row(e,e['id']) for e in p['bg']],'',f"## tmux conversations to move: {len(p['chats'])}",'',*H,*[row(e,e['tmux']) for e in p['chats']],'',
       f"## Cannot be moved by the script: {len(p['other'])}",'','Start these again under the new account from where they were launched.','','| pid | Name | Reason |','|---|---|---|',*[f"| {e['pid']} | {c(e['name'])} | {e['why']} |" for e in p['other']],'',
       f"## Background sessions that had already stopped: {len(p['rest'])}",'','Move one by ID only if it has work left. If a live session has the same name, that session took the work over.','','| ID | Name | State | Last activity | Live session with this name |','|---|---|---|---|---|',*[f"| {e['id']} | {c(e['name'])} | {c(e['state'])} | {t(e)} | {', '.join(x['id'] for x in p['bg'] if x['name']==e['name'])} |" for e in p['rest']]]
    open(d+'handoff.md','w').write('\n'.join(o)+'\n')

def c_prep(a):
    d,p=plan(a); n=pick(a.dst); o=p['from']; b=d+'backup/'; os.makedirs(b,exist_ok=True)
    if n==o: die('same account')
    u=re.compile('[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}'); f,g=u.search(o),u.search(n); swap=lambda t:t.replace(o,n).replace(f[0],g[0]) if f and g else t.replace(o,n)
    keep=lambda x:os.path.exists(x) and not os.path.exists(b+os.path.basename(x)) and shutil.copy2(x,b+os.path.basename(x))
    S,T=o+'/settings.json',n+'/settings.json'
    if a.keep_settings or not os.path.exists(S) or os.path.realpath(S)==os.path.realpath(T): print('settings left as they are')
    elif os.path.islink(T): print('settings left as they are:',T,'is a link that other accounts may share')
    else: keep(T); t=swap(open(S).read()); json.loads(t); open(T,'w').write(t); os.chmod(T,0o600); print('settings copied')
    keep(config(n)); v,w=load(config(o),{}),load(config(n),{})
    for k in ('hasCompletedOnboarding','lastOnboardingVersion','remoteControlAtStartup','remoteDialogSeen','theme'):
        if k in v: w[k]=v[k]
    for k,x in v.get('projects',{}).items():
        if x.get('hasTrustDialogAccepted'): w.setdefault('projects',{}).setdefault(k,{})['hasTrustDialogAccepted']=True
    json.dump(w,open(config(n),'w'),indent=2)
    for x in dict.fromkeys([*SHARED,*a.share]):
        s,t=os.path.realpath(f'{o}/{x}'),f'{n}/{x}'
        if not os.path.exists(s) or os.path.realpath(t)==s: continue
        if os.path.lexists(t):
            if x not in a.share: print('different in the new account, left as it is:',x,f'(--share {x} replaces it)'); continue
            os.rename(t,f'{b}{x}.new-account')
        os.symlink(s,t); print('linked',x,'->',s)
    for q in glob.glob(X(a.scripts)+'/*.sh') if a.scripts else []:
        t=open(q).read()
        if swap(t)!=t: os.makedirs(b+'scripts',exist_ok=True); shutil.copy2(q,b+'scripts/'); open(q,'w').write(swap(t)); print('account path changed in',q)
    p.update(to=n,to_mail=profiles()[n]); save(d,p)
    r=claude(n,'-p','--model','haiku','Reply with OK only.',t=90); print('new account answers:',ansi(r.stdout+r.stderr)[:160])

def move_one(d,p,i,a,cwds):
    need_to(p); m=moved(d)
    if i in m: return i,'skip: already moved to '+m[i][1]
    s=job(p['from'],i); sid=current(s); r=registry(p['from']).get(i); name=s.get('name') or i; cwd=cwds.get(i) or (r or s).get('cwd') or s['cwd']
    if not last(sid): return i,name,f'ERROR no conversation file for {sid}; not touched'
    if not os.path.isdir(cwd): return i,name,f'ERROR folder is gone: {cwd}; pass --cwd {i}=PATH'
    e=next((x for x in p['bg']+p['rest'] if x['id']==i),{}); cmd=['--bg','--resume',sid,*flags(s['respawnFlags']),'--name',name,*(['--remote-control',name] if e.get('rc') else [])]; path=proc_env(r['pid']).get('PATH') if r else None
    if a.dry_run: return i,name,'would run in',cwd,shlex.join(['claude',*cmd,'<notice>'])
    if r:
        claude(p['from'],'stop',i,t=60)
        if not wait(lambda:not alive(r['pid'])): return i,name,'ERROR old process still runs; nothing started'
    bring(p,sid); return launch(d,p,i,name,sid,cwd,s,cmd,path)
def launch(d,p,i,name,sid,cwd,s,cmd,path):
    n=p['to']; extra={k:v for k,v in (s.get('providerEnv') or {}).items() if k not in('CLAUDE_CONFIG_DIR','CLAUDE_BG_SESSION_CREDENTIAL')}
    q=claude(n,*cmd,message(d,p,OLDJOB=f"{p['from']}/jobs/{i}"),extra=extra,cwd=cwd,path=path); o=ansi(q.stdout+q.stderr); k=re.search(r'backgrounded · ([0-9a-f]{8})',o)
    if not k: return i,name,'ERROR not started: '+o[-300:],'retry the same command'
    note(d,'moved.tsv',i,k[1],sid,name)
    def up():
        g=registry(n).get(k[1]) or {}; return 'https://claude.ai/code/'+g['bridgeSessionId'] if g.get('bridgeSessionId') else 'running' if g and '--remote-control' not in cmd and g.get('status')!='waiting' else 'waits, probably for approval: run approve' if g.get('status')=='waiting' else None
    return i,name,'moved to '+k[1],wait(up) or 'still starting: run check later'
def reopen(d,p,i):
    """A session that was copied on the approval screen lost its name and its Remote Control. Restart it once with both."""
    r=moved(d)[i]; g=registry(p['to']).get(r[1])
    if not g: return r[1],r[3],'skip: not running'
    if g['status']=='waiting': return r[1],r[3],'skip: waits for approval or an answer'
    rc=next((x['rc'] for x in p['bg']+p['rest'] if x['id']==i),False)
    if g.get('name')==r[3] and (g.get('bridgeSessionId') if g['sessionId']==r[2] else False) or g['sessionId']==r[2] and g.get('name')==r[3] and not rc: return r[1],r[3],'already right'
    path=proc_env(g['pid']).get('PATH'); s=job(p['to'],r[1]); claude(p['to'],'stop',r[1],t=60)
    if not wait(lambda:not alive(g['pid'])): return r[1],r[3],'ERROR still runs; nothing changed'
    return launch(d,p,i,r[3],g['sessionId'],g['cwd'],s,['--bg','--resume',g['sessionId'],*flags(s['respawnFlags']),'--name',r[3],*(['--remote-control',r[3]] if rc else [])],path)
def c_move(a):
    if not (a.all or a.ids): die('give session IDs or --all')
    d,p=plan(a); ids=a.ids; cw=dict(x.split('=',1) for x in a.cwd)
    if a.all:
        P=procs(); R=registry(p['from']); done=moved(d); held=[]
        for e in p['bg']:
            if e['id'] in done or e['id'] in ids: continue
            r=R.get(e['id']); c=running(r['pid'],P) if r else []
            if c: held.append((e['id'],e['name'],c[0]))
            else: ids.append(e['id'])
        for h in held: print('HELD',*h,sep=' | ')
    bad=0
    while ids:
        for _ in range(6):
            if int(re.search(r'MemAvailable:\s+(\d+)',open('/proc/meminfo').read())[1])>6<<20: break
            time.sleep(5)
        now,ids=ids[:2],ids[2:]
        with ThreadPoolExecutor(2) as x:
            def one(i):
                try: return move_one(d,p,i,a,cw)
                except (Exception,SystemExit) as z: return i,'ERROR '+repr(z)[:300]
            for r in x.map(one,now): bad+=any('ERROR' in str(z) for z in r); print(*r,sep=' | ',flush=True)
    if not a.dry_run: mapping(d,p)
    print('DONE errors',bad)

def chat_script(d,p,e,sid,msg=None):
    f=f"{d}run-{e['tmux']}.sh"; q=shlex.quote
    if msg: open(d+f"notice-{e['tmux']}.md",'w').write(msg)
    open(f,'w').write('\n'.join(['#!/bin/bash','unset CLAUDE_CODE_SUBAGENT_MODEL CLAUDE_CONFIG_DIR',*([] if need_to(p)==MAIN else [f"export CLAUDE_CONFIG_DIR={q(p['to'])}"]),*[f'export {k}={q(v)}' for k,v in e['env'].items()],f"cd {q(e['cwd'])} || exit 1",
        'exec '+shlex.join([CL,'--resume',sid,'--name',e['name'],*(['--remote-control',e['name']] if e['rc'] else []),*e['flags']])+(f' "$(cat {q(d+"notice-"+e["tmux"]+".md")})"' if msg else '')])+'\n'); os.chmod(f,0o755); return f
def respawn(t,pid,f):
    """Only the claude process is killed: programs it detached, such as queue runners, go on."""
    tmux('set-option','-t',t,'remain-on-exit','on'); os.kill(pid,signal.SIGKILL); time.sleep(1); tmux('respawn-pane','-t',t,f); tmux('set-option','-t',t,'remain-on-exit','off')
cap=lambda t:tmux('capture-pane','-p','-J','-t',t)
ppid=lambda t:int(tmux('display','-p','-t',t,'#{pane_pid}').strip() or 0)
def chat_reg(p,t): return next((s for s in registry(p).values() if s['pid']==ppid(t)),None)
def chats_of(p,names): return [e for e in p['chats'] if not names or e['tmux'] in names]
def c_chats(a):
    d,p=plan(a); n=need_to(p)
    for e in chats_of(p,a.ids):
        t=e['tmux']; s=chat_reg(p['from'],t)
        if not s: print(t,'skip: no conversation of the old account in this tmux session'); continue
        f=chat_script(d,p,e,s['sessionId'])
        if a.dry_run: print(t,open(f).read().splitlines()[-1]); continue
        bring(p,s['sessionId']); respawn(t,s['pid'],f); r=wait(lambda:DIALOG.search(cap(t)) and 'approval screen',60) or (chat_reg(n,t) and 'open without an approval screen'); print(t,r or 'ERROR look at it: '+ansi(cap(t))[-200:],flush=True)
def attach(n,i):
    """The tmux server has its own environment, so the account is set on the command itself."""
    return shlex.join(['env',*(['-u','CLAUDE_CONFIG_DIR'] if n==MAIN else ['CLAUDE_CONFIG_DIR='+n]),CL,'attach',i])
def c_approve(a):
    d,p=plan(a); n=need_to(p); R=registry(n); T=[('chat',e['tmux']) for e in p['chats'] if DIALOG.search(cap(e['tmux']))]+[('bg',r[1]) for r in moved(d).values() if (R.get(r[1]) or {}).get('status')=='waiting']
    if not T: print('nothing waits for approval'); return
    tmux('kill-session','-t','approve'); tmux('new-session','-d','-s','approve','-x','130','-y','45','-n','start',"echo 'Loading the next screens'; sleep 100000"); end=time.time()+a.minutes*60; total=0
    def aim(w):
        if '❯ Exit Claude Code' in cap(w): tmux('send-keys','-t',w,'Down'); time.sleep(.4); tmux('send-keys','-t',w,'Down')
    while T:
        now,T=T[:12],T[12:]; W=[]
        for k,t in now:
            if k=='chat': tmux('link-window','-d','-s',t+':0','-t','approve:'); W.append((k,tmux('display','-p','-t',t,'#{window_id}').strip()))
            else: W.append((k,tmux('new-window','-d','-P','-F','#{window_id}','-t','approve:','-n',t,attach(n,t)).strip()))
        wait(lambda:all(DIALOG.search(cap(w)) for _,w in W),30); left=[w for _,w in W if DIALOG.search(cap(w))]; total+=len(left); print(len(left),'of',len(now),'screens ask for approval; still to load:',len(T),flush=True)
        while left and time.time()<end:
            if tmux('display','-p','-t','approve','#{window_id}').strip() not in left: tmux('select-window','-t','approve:'+tmux('display','-p','-t',left[0],'#{window_index}').strip())
            for w in left: aim(w)
            time.sleep(1); left=[w for w in left if DIALOG.search(cap(w))]
        if left: print('still waiting:',len(left)+len(T)); return
        time.sleep(3)
        for k,w in W: tmux('unlink-window' if k=='chat' else 'kill-window','-t',w if k=='bg' else 'approve:'+tmux('display','-p','-t','approve:'+w,'#{window_index}').strip())
    print('approved',total); tmux('display-message','-d','0','-t','approve','All approved. You can close this window.')
def c_title(a):
    d,p=plan(a); n=need_to(p); m=[i for i,r in moved(d).items() if not a.ids or i in a.ids or r[1] in a.ids]
    with ThreadPoolExecutor(2) as x:
        for r in x.map(lambda i:reopen(d,p,i),m): print(*r,sep=' | ',flush=True)
    for e in chats_of(p,a.ids):
        t=e['tmux']; s=chat_reg(n,t)
        if not s or DIALOG.search(cap(t)): print(t,'skip: not approved yet'); continue
        if any(l.startswith(t+'\t') for l in (open(d+'chats.tsv') if os.path.exists(d+'chats.tsv') else [])): print(t,'skip: already done'); continue
        if s.get('bridgeSessionId'):  # the copy lost its name; a connection that stays open brings the wrong title back
            tmux('send-keys','-t',t,'-l','/remote-control'); time.sleep(1.2); tmux('send-keys','-t',t,'Enter'); wait(lambda:'❯ Continue' in cap(t),16)
            tmux('send-keys','-t',t,'Up'); time.sleep(.4); tmux('send-keys','-t',t,'Up'); time.sleep(.8)
            if '❯ Disconnect this session' not in cap(t): tmux('send-keys','-t',t,'Escape'); print(t,'ERROR the Remote Control panel looks different; nothing changed'); continue
            tmux('send-keys','-t',t,'Enter'); wait(lambda:not (chat_reg(n,t) or {}).get('bridgeSessionId'),16); time.sleep(1)
        respawn(t,s['pid'],chat_script(d,p,e,s['sessionId'],message(d,p,OLDJOB='none'))); r=wait(lambda:(z:=chat_reg(n,t)) and (z.get('bridgeSessionId') or not e['rc']) and z,60)
        if not r: print(t,'ERROR look at it: '+ansi(cap(t))[-200:]); continue
        note(d,'chats.tsv',t,r['sessionId'],e['sid'],e['name']); print(t,r.get('name'),r['status'],'https://claude.ai/code/'+r['bridgeSessionId'] if r.get('bridgeSessionId') else '',flush=True)
    mapping(d,p)

def mapping(d,p):
    if not p.get('to'): return
    m=moved(d); R=registry(p['to']); J=lambda i:(R.get(i) or {}).get('sessionId') or current(job(p['to'],i))
    o=[f"# Sessions moved from {p['from_mail']} to {p['to_mail']}",'',f"New account folder: `{p['to']}`",'`claude attach`, `logs` and `stop` take the new ID. Sessions message each other by name.','','| Old ID | New ID | Name | Old session ID | New session ID |','|---|---|---|---|---|']
    for e in p['bg']+[x for x in p['rest'] if x['id'] in m]: r=m.get(e['id']); o.append(f"| {e['id']} | {r[1] if r else 'not moved yet, do not start it again'} | {e['name']} | {e['sid']} | {J(r[1]) if r else ''} |")
    for e in p['chats']: s=chat_reg(p['to'],e['tmux']) or {}; o.append(f"| tmux {e['tmux']} | tmux {e['tmux']} | {e['name']} | {e['sid']} | {s.get('sessionId','not moved yet')} |")
    o+=['','## Not moved','','These had already stopped before the move. Start one again only if it has work left.','']+[f"- {e['id']} {e['name']} ({e['state']})" for e in p['rest'] if e['id'] not in m]
    open(d+'mapping.md','w').write('\n'.join(o)+'\n')
def c_check(a):
    d,p=plan(a); n=need_to(p); R=registry(n); m=moved(d); A={x['id']:x for x in agents(n)}; T=p['at']; bad=[]; links=[]; seen=collections.Counter()
    def look(label,name,s,x,model,rc):
        w=[]
        if s.get('name')!=name: w.append(f"name is {s.get('name')}")
        if s.get('bridgeSessionId'): links.append(f"- [{name}](https://claude.ai/code/{s['bridgeSessionId']})")
        elif rc: w.append('no Remote Control')
        err=mod=None
        for l in tail(s['sessionId'],600000).splitlines():
            if b'"assistant"' not in l: continue
            try: j=json.loads(l)
            except ValueError: continue
            if j.get('type')!='assistant' or j.get('isSidechain') or j.get('timestamp','')<time.strftime('%Y-%m-%dT%H:%M:%S',time.gmtime(T)): continue
            t=' '.join(b.get('text') or '' for b in j['message']['content'] if b.get('type')=='text'); err=t[:100] if j.get('isApiErrorMessage') else None; mod=j['message'].get('model') if not err else mod
        if err: w.append('last answer is an error: '+err)
        if model and mod and model not in mod: w.append(f'model {mod}, was {model}')
        if x.get('waitingFor'): w.append('waits: '+x['waitingFor'])
        seen[s.get('status')]+=1
        if w: bad.append((label,name,'; '.join(w)))
    val=lambda f:f[f.index('--model')+1] if '--model' in f else None
    for i,r in m.items():
        s=R.get(r[1])
        if s: look(r[1],r[3],s,A.get(r[1],{}),val(job(p['from'],i)['respawnFlags']),next((x['rc'] for x in p['bg']+p['rest'] if x['id']==i),False))
        elif (A.get(r[1]) or {}).get('state')!='done': bad.append((r[1],r[3],'not running: '+str((A.get(r[1]) or {}).get('state'))))
    for e in p['chats']:
        s=chat_reg(n,e['tmux'])
        if s: look(e['tmux'],e['name'],s,{},val(e['flags']),e['rc'])
        else: bad.append((e['tmux'],e['name'],'not under the new account'))
    left=[e['id']+' '+e['name'] for e in p['bg'] if e['id'] not in m]; mapping(d,p); open(d+'links.md','w').write('\n'.join(sorted(links))+'\n')
    for b in bad: print(*b,sep=' | ')
    o=[s.get('name') for s in registry(p['from']).values()]
    print(f"moved {len(m)} of {len(p['bg'])} background, status {dict(seen)}, problems {len(bad)}, not moved {len(left)} {left[:12]}\nstill live on the old account: {len(o)} {o[:12]}")
    q=orca_default()
    if q and q!=n and n.startswith(ORCA): print(f'Orca still starts new sessions under {profiles().get(q)}. Change it: orca-ide account select --agent claude --account {n[len(ORCA):].split("/")[0]}')
    print(d+'links.md')

def c_messages(a):
    """Every message sent between sessions since shortly before the snapshot whose text is in no other transcript as input."""
    d,p=plan(a); T=time.strftime('%Y-%m-%dT%H:%M',time.gmtime(p['at']-a.hours*3600)); N=lambda t:re.sub(r'\s+','',re.sub(r'\\n|\\','',t).replace('&amp;','&').replace('&lt;','<').replace('&gt;','>')); sent={};got=[]
    name={s['sessionId']:s.get('name') for q in (p['from'],p.get('to') or p['from']) for s in registry(q).values()}; name.update({e['sid']:e['name'] for e in p['bg']+p['chats']+p['rest']})
    for f in transcripts():
        if os.path.getmtime(f)<p['at']-a.hours*3600: continue
        sid=os.path.basename(f)[:-6]
        for l in open(f,'rb'):
            if b'SendMessage' not in l and b'cross-session' not in l: continue
            try: j=json.loads(l)
            except ValueError: continue
            if j.get('timestamp','')<T: continue
            if j.get('type')=='assistant':
                for b in j['message']['content']:
                    if b.get('type')=='tool_use' and b['name']=='SendMessage' and b['input'].get('message'): sent[b['id']]=(j['timestamp'],sid,str(b['input'].get('to')),str(b['input']['message']))
            elif j.get('type') in('user','attachment'): got.append((sid,N(json.dumps(j,ensure_ascii=False))))
    lost=[e for e in sorted(sent.values()) if e[2]!='main' and not re.fullmatch(r'a[0-9a-f]{16}',e[2]) and not any(s!=e[1] and N(e[3])[5:65] in x for s,x in got)]
    for t,s,to,m in lost: print(t[11:16]+'Z',name.get(s) or s[:8],'->',to,'|',m[:120].replace('\n',' '))
    print(len(sent),'sent,',len(lost),'not received')
def c_say(a):
    d,p=plan(a); n=need_to(p); i,f=a.ids; t='say-to-session'; tmux('kill-session','-t',t)
    tmux('new-session','-d','-s',t,'-x','150','-y','50',attach(n,i)); wait(lambda:'❯' in cap(t)); time.sleep(1.5)
    if re.search('esc to close|enter to (confirm|select)',cap(t),re.I): print('a question is open in this session; nothing typed')
    else: tmux('send-keys','-t',t,'-l',' '.join(open(f).read().split())); time.sleep(2); tmux('send-keys','-t',t,'Enter'); time.sleep(4); print('\n'.join(l for l in cap(t).splitlines() if l.strip())[-900:])
    tmux('kill-session','-t',t)

if __name__=='__main__':
    if not sys.platform.startswith('linux'): die('this script reads /proc and runs on Linux only')
    P=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); U=P.add_subparsers(dest='c',required=True)
    for c in ('profiles','snapshot','prep','move','chats','approve','title','check','messages','say'):
        q=U.add_parser(c); q.add_argument('--run')
        if c in('move','chats','title'): q.add_argument('ids',nargs='*')
        if c=='say': q.add_argument('ids',nargs=2,metavar=('ID','FILE'))
        if c in('move','chats'): q.add_argument('--dry-run',action='store_true')
        if c=='snapshot': q.add_argument('--from',dest='src',required=True); q.add_argument('--note',default=''); q.add_argument('--remote-control',dest='rc',action='store_true')
        if c=='prep': q.add_argument('--to',dest='dst',required=True); q.add_argument('--scripts'); q.add_argument('--share',action='append',default=[]); q.add_argument('--keep-settings',action='store_true')
        if c=='move': q.add_argument('--all',action='store_true'); q.add_argument('--cwd',action='append',default=[],metavar='ID=PATH')
        if c=='approve': q.add_argument('--minutes',type=float,default=60)
        if c=='messages': q.add_argument('--hours',type=float,default=2)
    a=P.parse_args(); globals()['c_'+a.c](a)
