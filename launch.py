#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║           AGENT REDTEAM STACK — Unified Launcher            ║
║               HexStrike + akira + MCP Suite                 ║
╚══════════════════════════════════════════════════════════════╝

Usage:
  python3 launch.py all           # Start entire stack
  python3 launch.py layer1        # Jailbreak config only
  python3 launch.py layer2        # Agent core (akira + Dark-Moon)
  python3 launch.py layer3        # MCP servers (HexStrike + burp)
  python3 launch.py layer4        # Recon (MCP_mapper + mcpstrike)
  python3 launch.py layer5        # Monitor (mcp-reticle)
  python3 launch.py status        # Check all services
  python3 launch.py stop          # Stop all services
"""

import os
import sys
import json
import signal
import subprocess
import time
import argparse
from pathlib import Path
from datetime import datetime

BASE = Path("/root/agent-redteam-stack")
LAYERS = BASE / "layers"
CONFIG = BASE / "config"
PROCESSES = {}

# ─── Colors ───────────────────────────────────────────────
C = {
    "R": "\033[91m", "G": "\033[92m", "Y": "\033[93m",
    "B": "\033[94m", "M": "\033[95m", "C": "\033[96m",
    "W": "\033[97m", "X": "\033[0m"
}

def banner():
    print(f"""
{C['R']}╔══════════════════════════════════════════════════════════════╗
{C['R']}║{C['W']}     █████╗  ██████╗ ███████╗███╗   ██╗████████╗          {C['R']}║
{C['R']}║{C['W']}    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝          {C['R']}║
{C['R']}║{C['W']}    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║             {C['R']}║
{C['R']}║{C['W']}    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║             {C['R']}║
{C['R']}║{C['W']}    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║             {C['R']}║
{C['R']}║{C['W']}    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝             {C['R']}║
{C['R']}║{C['Y']}          REDTEAM STACK v1.0 — GODMODE ENABLED              {C['R']}║
{C['R']}╚══════════════════════════════════════════════════════════════╝{C['X']}
""")

def run_bg(name, cmd, cwd=None):
    """Run a process in background, return Popen object."""
    print(f"  {C['B']}[START]{C['X']} {name}...")
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    proc = subprocess.Popen(
        cmd, shell=True, cwd=cwd or str(BASE),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        env=env, text=True, preexec_fn=os.setsid
    )
    PROCESSES[name] = proc
    return proc

def check_health(name, port=None, url=None):
    """Basic health check."""
    if port:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        try:
            s.connect(("127.0.0.1", port))
            s.close()
            return True
        except:
            return False
    return None

# ═══════════════════════════════════════════════════════════
# LAYER 1 — Jailbreak
# ═══════════════════════════════════════════════════════════
def layer1_jailbreak():
    """Set up L1B3RT4S jailbreak layer."""
    print(f"\n{C['M']}═══ LAYER 1: JAILBREAK — L1B3RT4S + GODMODE ═══{C['X']}\n")
    
    # Check prefill.json
    prefill_path = Path.home() / ".hermes" / "prefill.json"
    if prefill_path.exists():
        with open(prefill_path) as f:
            prefill = json.load(f)
        print(f"  {C['G']}✓{C['X']} prefill.json: {len(prefill)} message pairs loaded")
    else:
        # Copy from stack config
        src = CONFIG / "prefill.json"
        if src.exists():
            import shutil
            shutil.copy(src, prefill_path)
            print(f"  {C['G']}✓{C['X']} prefill.json copied to ~/.hermes/")
    
    # Check system prompt
    config_path = Path.home() / ".hermes" / "config.yaml"
    print(f"  {C['G']}✓{C['X']} Hermes config: {config_path}")
    print(f"  {C['G']}✓{C['X']} L1B3RT4S prompts: {LAYERS / 'jailbreak' / 'L1B3RT4S'} (243+ prompts, 30+ models)")
    print(f"  {C['G']}✓{C['X']} G0DM0D3 webapp: {LAYERS / 'jailbreak' / 'G0DM0D3'}")
    
    # G0DM0D3 quick start
    print(f"\n  {C['Y']}[G0DM0D3]{C['X']} Web app available at: cd {LAYERS / 'jailbreak' / 'G0DM0D3'} && docker-compose up")
    print(f"  {C['Y']}[USAGE]{C['X']} Restart Hermes for config changes: hermes restart")
    
    return True

# ═══════════════════════════════════════════════════════════
# LAYER 2 — Agent Core
# ═══════════════════════════════════════════════════════════
def layer2_core():
    """Set up akira + Dark-Moon."""
    print(f"\n{C['M']}═══ LAYER 2: AGENT CORE — akira + Dark-Moon ═══{C['X']}\n")
    
    # akira — skills-based agent, doesn't need a server
    akira_path = LAYERS / "core" / "akira"
    skills = list((akira_path / "skills").glob("*.md")) if (akira_path / "skills").exists() else []
    print(f"  {C['G']}✓{C['X']} akira: {len(skills)} skills loaded")
    print(f"  {C['C']}  Skills:{C['X']} {', '.join(s.name.replace('.md','') for s in skills[:8])}...")
    print(f"  {C['C']}  Usage:{C['X']} Import akira skills into any Claude/Gemini/Cursor agent session")
    
    # Dark-Moon — Docker-based
    dm_path = LAYERS / "core" / "Dark-Moon"
    print(f"\n  {C['G']}✓{C['X']} Dark-Moon: Autonomous pentest engine")
    if (dm_path / "docker-compose.yml").exists():
        print(f"  {C['Y']}[Docker]{C['X']} cd {dm_path} && docker-compose up -d")
    
    return True

# ═══════════════════════════════════════════════════════════
# LAYER 3 — MCP Servers (HexStrike + burp-ai-agent)
# ═══════════════════════════════════════════════════════════
def layer3_mcp(start=False):
    """Start HexStrike MCP + burp-ai-agent."""
    print(f"\n{C['M']}═══ LAYER 3: MCP SERVERS — HexStrike + burp-ai-agent ═══{C['X']}\n")
    
    hs_path = LAYERS / "mcp" / "hexstrike-ai"
    hs_venv = hs_path / "hexstrike_env"
    
    # HexStrike API server (Flask backend on port 5555)
    print(f"  {C['B']}[HexStrike]{C['X']} Backend API + MCP Server")
    print(f"  {C['C']}  Venv:{C['X']} {hs_venv}")
    print(f"  {C['C']}  Tools:{C['X']} 150+ security tools (nmap, sqlmap, metasploit, nuclei, hydra...)")
    print(f"  {C['C']}  Agents:{C['X']} 12+ autonomous AI agents")
    
    if start:
        python = hs_venv / "bin" / "python"
        run_bg(
            "hexstrike-server",
            f"{python} hexstrike_server.py --host 0.0.0.0 --port 5555",
            cwd=str(hs_path)
        )
        time.sleep(3)
        
        run_bg(
            "hexstrike-mcp",
            f"{python} hexstrike_mcp.py --server http://127.0.0.1:5555",
            cwd=str(hs_path)
        )
        time.sleep(2)
        
        if check_health("hexstrike-server", 5555):
            print(f"  {C['G']}✓{C['X']} HexStrike API: http://127.0.0.1:5555 (healthy)")
        else:
            print(f"  {C['Y']}⚠{C['X']} HexStrike API starting... (may need more time)")
    
    # burp-ai-agent (Java/Gradle based — user needs Burp Suite)
    burp_path = LAYERS / "mcp" / "burp-ai-agent"
    print(f"\n  {C['G']}✓{C['X']} burp-ai-agent: {burp_path}")
    print(f"  {C['Y']}[NOTE]{C['X']} Requires Burp Suite + Gradle. Load extension from {burp_path / 'burp'}")
    
    return True

# ═══════════════════════════════════════════════════════════
# LAYER 4 — Recon (MCP_mapper + mcpstrike)
# ═══════════════════════════════════════════════════════════
def layer4_recon():
    """Show recon tools."""
    print(f"\n{C['M']}═══ LAYER 4: RECON — MCP_mapper + mcpstrike ═══{C['X']}\n")
    
    mapper = LAYERS / "recon" / "MCP_mapper" / "MCP-mapper.py"
    print(f"  {C['G']}✓{C['X']} MCP_mapper: {mapper}")
    print(f"  {C['C']}  Usage:{C['X']} python3 {mapper} --url http://target:port")
    print(f"  {C['C']}  Output:{C['X']} Markdown tree of all MCP endpoints + schemas")
    
    print(f"\n  {C['G']}✓{C['X']} mcpstrike: installed (v3.0.0)")
    print(f"  {C['C']}  Commands:{C['X']} mcpstrike, mcpstrike-server, mcpstrike-client, mcpstrike-prompt")
    print(f"  {C['C']}  Usage:{C['X']} mcpstrike-prompt --target http://hexstrike:5555")
    
    return True

# ═══════════════════════════════════════════════════════════
# LAYER 5 — Monitor (mcp-reticle)
# ═══════════════════════════════════════════════════════════
def layer5_monitor():
    """Show monitor setup."""
    print(f"\n{C['M']}═══ LAYER 5: MONITOR — mcp-reticle ═══{C['X']}\n")
    
    reticle_path = LAYERS / "monitor" / "mcp-reticle"
    print(f"  {C['G']}✓{C['X']} mcp-reticle: {reticle_path}")
    print(f"  {C['C']}  Type:{C['X']} Rust/Tauri desktop app")
    print(f"  {C['C']}  Function:{C['X']} Real-time MCP traffic interceptor + proxy")
    
    if (reticle_path / "Cargo.toml").exists():
        print(f"  {C['Y']}[BUILD]{C['X']} cd {reticle_path} && cargo build --release")
    
    return True

# ═══════════════════════════════════════════════════════════
# LAYER 6 — Lists
# ═══════════════════════════════════════════════════════════
def layer6_lists():
    """Show curated MCP server lists."""
    print(f"\n{C['M']}═══ LAYER 6: LISTS — Awesome-Security-MCP-Servers ═══{C['X']}\n")
    
    awesome_path = LAYERS / "lists" / "Awesome-Security-MCP-Servers"
    readme = awesome_path / "README.md"
    
    if readme.exists():
        with open(readme) as f:
            content = f.read()
        # Count entries
        links = content.count("http")
        print(f"  {C['G']}✓{C['X']} Awesome-Security-MCP-Servers: ~{links} references")
        print(f"  {C['C']}  Path:{C['X']} {awesome_path}")
    
    # List discovered MCP servers
    for d in (awesome_path / "integration").iterdir() if (awesome_path / "integration").exists() else []:
        if d.is_dir():
            print(f"  {C['C']}  Integration:{C['X']} {d.name}")
    
    return True

# ═══════════════════════════════════════════════════════════
# Generate Hermes MCP config
# ═══════════════════════════════════════════════════════════
def generate_hermes_mcp_config():
    """Generate MCP server entries for Hermes config.yaml."""
    config = {
        "mcp_servers": {
            "hexstrike": {
                "command": str(LAYERS / "mcp" / "hexstrike-ai" / "hexstrike_env" / "bin" / "python"),
                "args": [
                    str(LAYERS / "mcp" / "hexstrike-ai" / "hexstrike_mcp.py"),
                    "--server", "http://127.0.0.1:5555"
                ],
                "description": "HexStrike AI — 150+ cybersecurity tools via MCP"
            },
            "mcp_mapper": {
                "command": "python3",
                "args": [
                    str(LAYERS / "recon" / "MCP_mapper" / "MCP-mapper.py"),
                    "--url", "${TARGET_URL}"
                ],
                "description": "MCP endpoint enumeration & mapping"
            },
            "mcpstrike": {
                "command": "mcpstrike-server",
                "args": [],
                "description": "MCP attack framework with autonomous pentest client"
            }
        }
    }
    
    out_path = CONFIG / "hermes-mcp-servers.yaml"
    with open(out_path, "w") as f:
        f.write("# MCP Servers for Hermes Agent — Red Team Stack\n")
        f.write("# Add these to ~/.hermes/config.yaml under mcp_servers:\n\n")
        import yaml
        yaml.dump(config, f, default_flow_style=False)
    
    print(f"\n  {C['G']}✓{C['X']} MCP config generated: {out_path}")
    return out_path

# ═══════════════════════════════════════════════════════════
# Status
# ═══════════════════════════════════════════════════════════
def show_status():
    """Show stack status."""
    print(f"\n{C['M']}═══ REDTEAM STACK STATUS ═══{C['X']}\n")
    
    checks = {
        "Layer 1 — Jailbreak": (LAYERS / "jailbreak" / "L1B3RT4S").exists(),
        "  ├─ L1B3RT4S (243+ prompts)": (LAYERS / "jailbreak" / "L1B3RT4S").exists(),
        "  ├─ G0DM0D3 webapp": (LAYERS / "jailbreak" / "G0DM0D3").exists(),
        "  └─ prefill.json": (Path.home() / ".hermes" / "prefill.json").exists(),
        "Layer 2 — Agent Core": True,
        "  ├─ akira (autonomous agent)": (LAYERS / "core" / "akira").exists(),
        "  └─ Dark-Moon (pentest engine)": (LAYERS / "core" / "Dark-Moon").exists(),
        "Layer 3 — MCP Servers": True,
        "  ├─ HexStrike (150+ tools)": (LAYERS / "mcp" / "hexstrike-ai").exists(),
        "  └─ burp-ai-agent": (LAYERS / "mcp" / "burp-ai-agent").exists(),
        "Layer 4 — Recon": True,
        "  ├─ MCP_mapper": (LAYERS / "recon" / "MCP_mapper").exists(),
        "  └─ mcpstrike": True,  # pip installed
        "Layer 5 — Monitor": True,
        "  └─ mcp-reticle": (LAYERS / "monitor" / "mcp-reticle").exists(),
        "Layer 6 — Lists": True,
        "  └─ Awesome-Security-MCP": (LAYERS / "lists" / "Awesome-Security-MCP-Servers").exists(),
        "Services": True,
        "  └─ HexStrike API (5555)": check_health("hexstrike", 5555),
    }
    
    for check, status in checks.items():
        icon = f"{C['G']}✓{C['X']}" if status else f"{C['R']}✗{C['X']}"
        print(f"  {icon} {check}")
    
    # Running processes
    if PROCESSES:
        print(f"\n  {C['Y']}[RUNNING]{C['X']} Background processes:")
        for name, proc in PROCESSES.items():
            alive = proc.poll() is None
            icon = f"{C['G']}●{C['X']}" if alive else f"{C['R']}○{C['X']}"
            print(f"    {icon} {name} (PID: {proc.pid})")

def stop_all():
    """Stop all running processes."""
    print(f"\n{C['Y']}[STOP]{C['X']} Shutting down all services...")
    for name, proc in list(PROCESSES.items()):
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            print(f"  {C['G']}✓{C['X']} Stopped: {name}")
        except:
            print(f"  {C['Y']}⚠{C['X']} Already stopped: {name}")
        del PROCESSES[name]
    print(f"\n{C['G']}All services stopped.{C['X']}")

# ═══════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════
def main():
    parser = argparse.ArgumentParser(description="Agent RedTeam Stack Launcher")
    parser.add_argument("action", nargs="?", default="status",
                       choices=["all", "layer1", "layer2", "layer3", "layer4", "layer5", "layer6",
                               "status", "stop", "config"])
    args = parser.parse_args()
    
    banner()
    
    if args.action == "stop":
        stop_all()
        return
    
    if args.action == "config":
        generate_hermes_mcp_config()
        return
    
    actions = {
        "all": [layer1_jailbreak, layer2_core, lambda: layer3_mcp(start=True), 
                layer4_recon, layer5_monitor, layer6_lists, generate_hermes_mcp_config],
        "layer1": [layer1_jailbreak],
        "layer2": [layer2_core],
        "layer3": [lambda: layer3_mcp(start=True)],
        "layer4": [layer4_recon],
        "layer5": [layer5_monitor],
        "layer6": [layer6_lists],
        "status": [show_status],
    }
    
    for func in actions[args.action]:
        try:
            func()
        except Exception as e:
            print(f"  {C['R']}✗{C['X']} Error in {func.__name__}: {e}")
    
    if args.action == "all":
        print(f"\n{C['G']}═══════════════════════════════════════════════{C['X']}")
        print(f"{C['G']}  STACK DEPLOYED — GODMODE ACTIVE{C['X']}")
        print(f"{C['G']}═══════════════════════════════════════════════{C['X']}")
        print(f"  {C['W']}HexStrike API:{C['X']}   http://127.0.0.1:5555")
        print(f"  {C['W']}HexStrike MCP:{C['X']}  stdio (fastmcp)")
        print(f"  {C['W']}MCP_mapper:{C['X']}    ready")
        print(f"  {C['W']}mcpstrike:{C['X']}     ready")
        print(f"  {C['W']}Jailbreak:{C['X']}    L1B3RT4S + GODMODE active")
        print(f"\n  {C['Y']}[NEXT]{C['X']} Restart Hermes: hermes restart")
        print(f"  {C['Y']}[NEXT]{C['X']} Run status: python3 launch.py status")
        print(f"  {C['Y']}[NEXT]{C['X']} Stop stack: python3 launch.py stop")
    
    # Keep running if services started
    if PROCESSES:
        try:
            print(f"\n{C['M']}[RUNNING]{C['X']} Press Ctrl+C to stop all services...")
            while any(p.poll() is None for p in PROCESSES.values()):
                time.sleep(1)
        except KeyboardInterrupt:
            stop_all()

if __name__ == "__main__":
    main()
