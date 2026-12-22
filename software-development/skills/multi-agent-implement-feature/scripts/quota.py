import json, os, shutil, subprocess, sys, threading, time
from pathlib import Path

HOME = Path(os.environ.get("CODEX_HOME") or Path.home()/".codex").resolve()


def read_limits():
    if not HOME.is_dir(): raise RuntimeError("No Codex home")
    os.chdir(HOME)
    exe = shutil.which("codex.exe") or shutil.which("codex.cmd") or shutil.which("codex")
    if not exe:
        raise RuntimeError("Codex CLI missing")
    with subprocess.Popen([exe, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True, encoding="utf8",
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)) as p:
        def expire():
            if os.name == "nt":
                subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"],
                               capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
            else:
                p.kill()
        timer = threading.Timer(20, expire)
        timer.start()
        try:
            def rpc(method, ident=None, params=None):
                msg = dict(method=method, params=params or {})
                if ident is not None:
                    msg["id"] = ident
                print(json.dumps(msg), file=p.stdin, flush=True)
                if ident is None:
                    return
                for line in p.stdout:
                    obj = json.loads(line)
                    if obj.get("id") == ident and "method" not in obj:
                        if "error" in obj:
                            raise RuntimeError("Codex RPC error: "+method)
                        return obj["result"]
                raise RuntimeError("Codex closed or timed out")
            rpc("initialize", 1, {"clientInfo":{"name":"quota_popup","version":"1.0"}})
            rpc("initialized")
            return rpc("account/rateLimits/read", 2)["rateLimits"]
        finally:
            p.stdin.close()
            try:
                p.wait(2)
            except subprocess.TimeoutExpired:
                expire()
            timer.cancel()


def windows(snapshot):
    return {k:v for k in ("primary","secondary") if (v:=snapshot.get(k))}


def summarize(snapshot):
    rows = []
    for name, window in windows(snapshot).items():
        used = window["usedPercent"]
        if not 0 <= used <= 100:
            raise ValueError()
        rows.append(dict(window=name, minutes=window.get("windowDurationMins"),
                         remaining=100-used, reset=window.get("resetsAt")))
    if not rows:
        return {"status":"unavailable"}
    return {"status":"ask" if any(r["remaining"] < 10 for r in rows) else "ok",
            "windows":rows}


if __name__ == "__main__":
    try:
        print(json.dumps(summarize(read_limits())))
    except Exception:
        print(json.dumps({"status":"unavailable"}))
