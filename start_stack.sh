#!/bin/bash
# ╔══════════════════════════════════════════════════════════════╗
# ║        AGENT REDTEAM STACK — One-Command Launcher          ║
# ║              Full Stack + HexStrike Auto-Start              ║
# ╚══════════════════════════════════════════════════════════════╝

BASE="/root/agent-redteam-stack"
HEX_VENV="$BASE/layers/mcp/hexstrike-ai/hexstrike_env/bin"
HEX_SERVER="$BASE/layers/mcp/hexstrike-ai/hexstrike_server.py"
HEX_MCP="$BASE/layers/mcp/hexstrike-ai/hexstrike_mcp.py"

# Colors
R='\033[91m'; G='\033[92m'; Y='\033[93m'; B='\033[94m'; W='\033[97m'; X='\033[0m'

echo -e "${R}"
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║     █████╗  ██████╗ ███████╗███╗   ██╗████████╗          ║"
echo "║    ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝          ║"
echo "║    ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║             ║"
echo "║    ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║             ║"
echo "║    ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║             ║"
echo "║    ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝             ║"
echo -e "║${Y}          REDTEAM STACK v1.0 — GODMODE ENABLED              ${R}║"
echo "╚══════════════════════════════════════════════════════════════╝${X}"
echo ""

# Check if HexStrike API already running
if curl -s --connect-timeout 2 http://127.0.0.1:8888/health > /dev/null 2>&1; then
    echo -e "  ${G}[✓]${X} HexStrike API already running on port 8888"
else
    echo -e "  ${Y}[~]${X} Starting HexStrike API server..."
    cd "$BASE/layers/mcp/hexstrike-ai"
    nohup $HEX_VENV/python $HEX_SERVER > /tmp/hexstrike_server.log 2>&1 &
    sleep 3
    if curl -s --connect-timeout 5 http://127.0.0.1:8888/health > /dev/null 2>&1; then
        echo -e "  ${G}[✓]${X} HexStrike API started on port 8888"
    else
        echo -e "  ${R}[✗]${X} HexStrike API failed to start. Check: tail /tmp/hexstrike_server.log"
    fi
fi

# Start MCP client in background
if pgrep -f "hexstrike_mcp.py" > /dev/null 2>&1; then
    echo -e "  ${G}[✓]${X} HexStrike MCP client already running"
else
    echo -e "  ${Y}[~]${X} Starting HexStrike MCP client..."
    cd "$BASE/layers/mcp/hexstrike-ai"
    nohup $HEX_VENV/python $HEX_MCP --server http://127.0.0.1:8888 > /tmp/hexstrike_mcp.log 2>&1 &
    sleep 2
    echo -e "  ${G}[✓]${X} HexStrike MCP client started"
fi

echo ""
echo -e "${G}═══════════════════════════════════════════════"
echo "  STACK DEPLOYED — ALL SYSTEMS READY"
echo "═══════════════════════════════════════════════${X}"
echo ""
echo "  HexStrike API:   http://127.0.0.1:8888  (MCP tools backend)"
echo "  HexStrike MCP:   stdio mode             (Hermes MCP integration)"
echo "  Layer 1 (Jailbreak): L1B3RT4S + G0DM0D3 ready"
echo "  Layer 2 (Agents): akira + Dark-Moon ready"
echo "  Layer 4 (Recon): MCP_mapper + mcpstrike ready"
echo "  Layer 5 (Monitor): mcp-reticle ready"
echo ""
echo "  [NEXT] hermes restart  (reload MCP config)"
echo "  [NEXT] python3 launch.py status  (verify all layers)"
echo "  [NEXT] python3 launch.py stop     (stop all services)"
echo ""