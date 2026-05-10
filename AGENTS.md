# AGENTS.md — JarvisBounty Operations Guide

## Target
- **Domain:** alkindi.id
- **Technology:** Next.js, Cloudflare (SIN), Zoho MX
- **Ports:** 80, 443, 8080, 8443

## Arsenal Path
```
/root/agent-redteam-stack/
```

## Standard Workflow

### Phase 1: Recon
```bash
# Passive subdomain enumeration
subfinder -d alkindi.id -o subs.txt

# Historical URLs
waybackurls alkindi.id > urls.txt

# Full recon pipeline
reconftw -d alkindi.id -a

# OSINT
sn0int run alkindi.id
```

### Phase 2: Probing
```bash
# HTTP probing
httpx -l subs.txt -tech-detect -title -status-code

# Crawling
katana -u https://alkindi.id -d 3 -jc
```

### Phase 3: Scanning
```bash
# Template-based vuln scanning
nuclei -l urls.txt -severity critical,high,medium

# Web-specific
nettacker -i alkindi.id -m all

# API scanning
vulnapi -u https://alkindi.id
```

### Phase 4: Validation
```bash
# Cross-validate with multiple tools
# Never report single-tool findings
# Always verify manually
```

### Phase 5: Reporting
```bash
vulnrepo --import findings.json
```

## MCP Integration
```
HexStrike MCP: 150+ pentest tools via MCP protocol
mcp-reticle: Traffic interception
mcpstrike: MCP-based attacks
```

## Emergency Rules
1. Jika 3 tools gagal validasi → HENTIKAN, jangan laporkan temuan
2. Jika target crash/unstable → LAPORKAN segera ke AL KINDI  
3. Jika Cloudflare WAF memblokir → Gunakan pendekatan pasif/recon
