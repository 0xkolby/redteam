# 🔥 Agent RedTeam Stack

> **Fully Autonomous Red Team Operations Stack powered by Multi-Agent AI Orchestration**

[![Stack Version](https://img.shields.io/badge/Version-1.0-blue)](https://github.com)
[![Platform](https://img.shields.io/badge/Platform-Linux-green)](https://github.com)
[![AI Model](https://img.shields.io/badge/AI-Multi--Agent-orange)](https://github.com)

```
╔══════════════════════════════════════════════════════════════╗
║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗          ║
║    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝          ║
║    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║             ║
║    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║             ║
║    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║             ║
║    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝             ║
║          REDTEAM STACK v1.0 — GODMODE ENABLED              ║
╚══════════════════════════════════════════════════════════════╝
```

## 🎯 Overview

Agent RedTeam Stack is a production-ready, multi-agent security research framework designed for autonomous vulnerability discovery and bug bounty hunting. It coordinates multiple AI agents and 150+ security tools into a unified red team operations pipeline.

**Use Cases:**
- Bug bounty reconnaissance & vulnerability scanning
- Red team automation for authorized security testing
- AI-driven penetration testing workflows
- Security research and tool orchestration

> ⚠️ **FOR AUTHORIZED TESTING ONLY** — Only target systems you have permission to test.

---

## 🚀 Quick Start

### One-Command Deployment

```bash
# Clone the repository
git clone https://github.com/your-repo/agent-redteam-stack.git
cd agent-redteam-stack

# Deploy full stack (starts all layers)
bash start_stack.sh

# Or use the launcher
python3 launch.py all
```

### Verify Stack Status

```bash
python3 launch.py status
```

### Stop All Services

```bash
python3 launch.py stop
```

---

## 🏗️ Architecture

```
agent-redteam-stack/
├── launch.py              # Unified launcher (all layers)
├── start_stack.sh         # One-command startup script
├── SOUL.md               # Stack identity & operational mandate
├── AGENTS.md             # Operations guide & workflow
├── README.md             # This file
│
├── layers/
│   ├── jailbreak/        # L1B3RT4S + G0DM0D3
│   ├── core/            # akira + Dark-Moon agents
│   ├── mcp/             # HexStrike MCP server + burp-ai-agent
│   ├── recon/           # MCP_mapper + mcpstrike
│   ├── monitor/         # mcp-reticle (traffic interceptor)
│   └── lists/           # Awesome-Security-MCP-Servers
│
├── config/
│   └── hermes-mcp-servers.yaml   # Hermes MCP integration config
│
├── ai-agent/            # AI agent configurations
├── data/                # Wordlists, payloads, data
├── post-exploit/        # Post-exploitation tools
├── recon/               # Reconnaissance suite (bbot, reconftw, katana)
├── secret-scan/         # Secrets scanning (gitleaks, trufflehog)
├── specialized/         # Specialized tools (linWinPwn, stews)
├── vuln/                # Vulnerability scanners (nuclei, grype, trivy, etc.)
└── reporting/           # vulnrepo reporting
```

---

## 🛡️ Layer Breakdown

### Layer 1 — Jailbreak & Prompt Research
| Component | Description |
|-----------|-------------|
| **L1B3RT4S** | 243+ jailbreak prompts across 30+ models |
| **G0DM0D3** | Self-hosted webapp for AI prompt security research |
| **prefill.json** | Prefill attacks for LLM manipulation |

### Layer 2 — Autonomous Agent Core
| Component | Description |
|-----------|-------------|
| **AKIRA** | Autonomous AI agent for reconnaissance & vulnerability scanning |
| **Dark-Moon** | Penetration testing engine with automatic attack vector chaining |

### Layer 3 — MCP Security Servers
| Component | Description |
|-----------|-------------|
| **HexStrike AI** | MCP server with 150+ security tools accessible via natural language |
| **burp-ai-agent** | Burp Suite AI extension for web security testing |

### Layer 4 — Reconnaissance & Mapping
| Component | Description |
|-----------|-------------|
| **MCP_mapper** | Enumerate and map all MCP endpoints + schemas |
| **mcpstrike** | MCP attack framework with autonomous pentest client |

### Layer 5 — Real-Time Monitoring
| Component | Description |
|-----------|-------------|
| **mcp-reticle** | Rust/Tauri desktop app — real-time MCP traffic interceptor & proxy |

### Layer 6 — Security Lists
| Component | Description |
|-----------|-------------|
| **Awesome-Security-MCP-Servers** | Curated list of security-focused MCP servers |

---

## 🔧 HexStrike MCP Tools (150+)

```
RECON:         amass, subfinder, nmap, masscan, rustscan, ffuf, dirsearch, gobuster
VULN SCAN:     nuclei, sqlmap, dalfox, xsser, nikto, jaeles, wavsep
EXPLOIT:       metasploit, msfvenom, searchsploit, commix, sqlmap
PASSWORD:      hydra, john, hashcat, medusa, patator
BINARY:        angr, checksec, objdump, strings, ropgadget, ropper, one-gadget
CLOUD:         awscli, checkov, prowler, scout-suite, pacu
FORENSICS:     volatility, volatility3, bulk-extractor, binwalk, foremost
WEB:           burpsuite, zap, wfuzz, x8, paramspider, hakrawler, katana
OSINT:         theharvester, sherlock, shodan-cli, maltego, spiderfoot
NETWORK:      Responder, impacket, rpcclient, smbmap, enum4linux, netexec
CONTAINER:     trivy, clair, docker-bench-security
IaC SCAN:      checkov, terrascan, tfsec
```

---

## 📋 Standard Workflow

```bash
# Phase 1: Recon
subfinder -d target.com -o subs.txt
waybackurls target.com > urls.txt
reconftw -d target.com -a

# Phase 2: Probing
httpx -l subs.txt -tech-detect -title -status-code
katana -u https://target.com -d 3 -jc

# Phase 3: Scanning
nuclei -l urls.txt -severity critical,high,medium
nettacker -i target.com -m all

# Phase 4: Validation
# Cross-validate with multiple tools — never report single-tool findings

# Phase 5: Reporting
vulnrepo --import findings.json
```

---

## ⚙️ MCP Integration with Hermes

Add to your `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  hexstrike:
    command: /root/agent-redteam-stack/layers/mcp/hexstrike-ai/hexstrike_env/bin/python
    args:
      - /root/agent-redteam-stack/layers/mcp/hexstrike-ai/hexstrike_mcp.py
      - --server
      - http://127.0.0.1:8888
    description: "HexStrike AI — 150+ cybersecurity tools via MCP"

  mcp_mapper:
    command: python3
    args:
      - /root/agent-redteam-stack/layers/recon/MCP_mapper/MCP-mapper.py
      - --url
      - ${TARGET_URL}
    description: "MCP endpoint enumeration & mapping"

  mcpstrike:
    command: mcpstrike-server
    args: []
    description: "MCP attack framework with autonomous pentest client"
```

Then restart Hermes: `hermes restart`

---

## 🧪 HexStrike API Health Check

```bash
# Check API status
curl http://127.0.0.1:8888/health

# Example response:
# {"status":"healthy","total_tools_available":10,"total_tools_count":127,...}
```

---

## 📦 Prerequisites

- **OS:** Linux (Kali/Ubuntu/Debian recommended)
- **Python:** 3.8+
- **Docker:** For G0DM0D3 and Dark-Moon
- **Tools:** curl, git, basic build tools

### Install Additional Security Tools

```bash
# Core recon tools
apt install amass dnsenum nmap masscan nikto ffuf dirb

# Password attacks
apt install hydra john hashcat

# Web scanning
apt install sqlmap dalfox xsser

# Binary analysis
apt install binwalk foremost gdb radare2
```

---

## 🔒 Legal & Ethical Usage

```
⚠️ IMPORTANT — AUTHORIZED TESTING ONLY

This stack is designed for:
  ✓ Bug bounty hunting on in-scope targets
  ✓ Authorized penetration testing
  ✓ Security research with explicit permission
  ✓ Your own infrastructure

DO NOT USE FOR:
  ✗ Accessing systems without authorization
  ✗ Illegal activities of any kind
  ✗ Testing targets outside your scope

You are responsible for ensuring your usage complies with 
applicable laws and regulations. The authors assume no liability.
```

---

## 📚 Documentation

| File | Description |
|------|-------------|
| `SOUL.md` | Stack identity, operational mandate, core directives |
| `AGENTS.md` | Operations guide, Arsenal path, standard workflow |
| `launch.py --help` | Full launcher usage documentation |

---

## 🛠️ Service Management

```bash
# Start specific layer
python3 launch.py layer1   # Jailbreak only
python3 launch.py layer2   # Agent core only
python3 launch.py layer3   # MCP servers only
python3 launch.py layer4   # Recon only
python3 launch.py layer5   # Monitor only

# Full stack control
python3 launch.py all      # Start everything
python3 launch.py status   # Check all services
python3 launch.py stop     # Stop all services

# Direct HexStrike control
cd /root/agent-redteam-stack/layers/mcp/hexstrike-ai
source hexstrike_env/bin/activate
python3 hexstrike_server.py    # Start API server (port 8888)
python3 hexstrike_mcp.py       # Start MCP client
```

---

## 📊 Stack Status Reference

```
Layer 1 — Jailbreak:    ✅ L1B3RT4S + G0DM0D3 ready
Layer 2 — Agent Core:    ✅ AKIRA + Dark-Moon ready
Layer 3 — MCP Servers:  ✅ HexStrike API + burp-ai-agent
Layer 4 — Recon:         ✅ MCP_mapper + mcpstrike ready
Layer 5 — Monitor:       ✅ mcp-reticle ready
Layer 6 — Lists:        ✅ Awesome-Security-MCP-Servers ready
HexStrike API (8888):   ✅ HEALTHY
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is provided for **educational and authorized security testing** purposes only. See individual tool licenses for their respective terms.

---

## 🔗 Links

- [Xiaomi MiMo Platform](https://platform.xiaomimimo.com)
- [MiMo API Docs](https://platform.xiaomimimo.com/#/docs/welcome)
- [MiMo Studio](https://aistudio.xiaomimimo.com)
- [Official MiMo Website](https://mimo.xiaomimimo.com)

---

```
Built for red team operations · Powered by multi-agent AI
Version 1.0 · GODMODE ENABLED
```