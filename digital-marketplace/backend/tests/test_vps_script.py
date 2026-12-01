"""The VPS assessment script must be read-only, secret-free and correct about ports (it is run on a shared production host)."""
import os
import re
import socket
import subprocess
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "vps_readonly_assessment.sh"


def run(extra_env=None):
    env = {**os.environ, "AMW_PORTS": "18080 18081", **(extra_env or {})}
    return subprocess.run(["bash", str(SCRIPT)], capture_output=True, text=True, env=env, timeout=120)


def test_script_has_no_mutating_commands():
    text = SCRIPT.read_text()
    code = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
    code = re.sub(r"<<'TXT'.*?\nTXT\n", "", code, flags=re.S)
    for bad in (r"\bsudo\b", r"\brm\b", r"\bmkdir\b", r"\bchmod\b", r"\bchown\b", r"\btee\b", r"\bdocker (run|rm|stop|start|restart|exec|pull|build|kill|compose (up|down|restart))",
                r"\bsystemctl (start|stop|restart|reload|enable|disable)", r"\bapt(-get)?\b", r"\bpip\b", r"\bcurl\b", r"\bwget\b", r"\bnginx -s\b", r"(^|[;&|(]\s*)kill\b", r"\bmv\b", r"\bcp\b"):
        assert not re.search(bad, code), f"mutating/network command found: {bad}"
    stripped = re.sub(r"'[^']*'", "''", re.sub(r'"[^"]*"', '""', code))  # ignore text inside quotes (awk programs, messages)
    for m in re.finditer(r"(?<![0-9&<])>>?\s*(\S+)", stripped):
        assert m.group(1).startswith(("/dev/null", "&")), f"output redirect to a file found: {m.group(0)}"


def test_output_never_contains_secrets_or_environment():
    canary = "SUPERSECRET-CANARY-9f3a"
    r = run({"AMW_SECRET_KEY": canary, "AMW_SECRET_ANTHROPIC_API_KEY": canary, "POSTGRES_PASSWORD": canary})
    assert canary not in r.stdout and canary not in r.stderr
    for h in ("==== 1. CPU", "==== 2. Memory and swap", "==== 3. Disk", "==== 4. Docker", "==== 5. Other applications", "==== 6. Reverse proxy", "==== 7. Estimated", "==== 8. Summary"):
        assert h in r.stdout, h


def test_port_check_detects_a_listening_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); s.listen(1); port = s.getsockname()[1]
    try:
        r = run({"AMW_PORTS": str(port)})
        assert f"port {port} is already in use" in r.stdout and r.returncode == 1
    finally:
        s.close()
    r = run({"AMW_PORTS": str(port)})
    assert f"port {port} is free" in r.stdout
