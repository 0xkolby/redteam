import asyncio
import json
import sys
import argparse
import re
from typing import Dict, Any, List

try:
    from fastmcp import Client
except ImportError:
    print("[!] Error: 'fastmcp' is missing. Install it with: pip install fastmcp")
    sys.exit(1)

# --- Configuration ---
PREVIEW_LENGTH = 1000  # Max chars to preview in Markdown/Console

# --- Generators ---

def format_schema(schema: Dict) -> str:
    """Helper to format JSON schema for Markdown/Docstrings."""
    try:
        json_str = json.dumps(schema, indent=2)
        return "\n".join([f"    {line}" for line in json_str.splitlines()])
    except:
        return "    (Invalid Schema)"

def generate_markdown_tree(data: Dict[str, Any]) -> str:
    """Generates a clean, Obsidian-compatible Markdown tree."""
    lines = []
    lines.append(f"# MCP Server Map: {data['target_url']}")
    lines.append(f"**Generated:** `mcp_map.py` | **Status:** Connected")
    
    # --- Resources ---
    lines.append("\n" + "---")
    lines.append("## 📂 Resources (Queried)")
    
    if not data['resources']:
        lines.append("> *No resources exposed.*")
    
    for res in data['resources']:
        lines.append(f"\n### {res['name']}")
        lines.append(f"- **URI:** `{res['uri']}`")
        if res.get('description'):
            lines.append(f"- **Description:** {res['description']}")
        
        if 'error' in res:
            lines.append(f"- ⚠️ **Read Error:** `{res['error']}`")
        elif 'content' in res:
            content_preview = res['content']
            label = "Content Preview (Truncated)" if len(content_preview) >= PREVIEW_LENGTH else "Content"
            
            # Detect JSON vs Text for highlighting
            lang = "json" if isinstance(content_preview, (dict, list)) else "text"
            formatted_content = format_schema(content_preview) if lang == "json" else str(content_preview)
            
            lines.append(f"- **{label}:**")
            lines.append(f"``` {lang}")
            lines.append(formatted_content)
            lines.append("```")

    # --- Templates ---
    lines.append("\n" + "---")
    lines.append("## 📄 Resource Templates")
    
    if not data['resource_templates']:
        lines.append("> *No templates exposed.*")
        
    for tmpl in data['resource_templates']:
        lines.append(f"\n### {tmpl['name']}")
        lines.append(f"- **URI Pattern:** `{tmpl['uri_template']}`")
        if tmpl.get('description'):
            lines.append(f"- **Description:** {tmpl['description']}")

    # --- Tools ---
    lines.append("\n" + "---")
    lines.append("## 🛠️ Tools")
    
    if not data['tools']:
        lines.append("> *No tools exposed.*")
        
    for tool in data['tools']:
        lines.append(f"\n### {tool['name']}")
        if tool.get('description'):
            lines.append(f"> {tool['description']}")
        
        params = list(tool['schema'].get('properties', {}).keys())
        param_str = ", ".join(params) if params else "No input"
        lines.append(f"- **Inputs:** `{param_str}`")
        lines.append("- **Schema:**")
        lines.append("```json")
        lines.append(json.dumps(tool['schema'], indent=2))
        lines.append("```")

    return "\n".join(lines)

def generate_client_stub(data: Dict[str, Any], filename: str):
    """Generates a robust, error-handling Python client script."""
    
    url = data['target_url']
    
    # Header & Helper Functions
    code = [
        "import asyncio",
        "import json",
        "from fastmcp import Client",
        "",
        f"# --- Target Configuration ---",
        f"TARGET_URL = '{url}'",
        "",
        "client = Client(TARGET_URL)",
        "",
        "# --- Helpers ---",
        "async def safe_read(uri):",
        "    \"\"\"Helper to read a resource with error handling.\"\"\"",
        "    print(f'\\n[?] Reading Resource: {uri}')",
        "    try:",
        "        result = await client.read_resource(uri)",
        "        # Handle list return type from SDK",
        "        if result and isinstance(result, list) and hasattr(result[0], 'text'):",
        "            print(f'[+] Content:\\n{result[0].text}')",
        "        elif result and hasattr(result, 'contents'): # Handle object return type",
        "             for item in result.contents:",
        "                 if hasattr(item, 'text'):",
        "                     print(f'[+] Content:\\n{item.text}')",
        "        else:",
        "            print(f'[+] Raw Result: {result}')",
        "    except Exception as e:",
        "        print(f'[!] Failed: {e}')",
        "",
        "async def safe_tool(name, args):",
        "    \"\"\"Helper to call a tool with error handling.\"\"\"",
        "    print(f'\\n[?] Calling Tool: {name} with {args}')",
        "    try:",
        "        result = await client.call_tool(name=name, arguments=args)",
        "        print(f'[+] Result:')",
        "        print(result)",
        "    except Exception as e:",
        "        print(f'[!] Failed: {e}')",
        "",
        "# --- Main Execution ---",
        "async def main():",
        "    async with client:",
        "        print(f'[*] Connected to {TARGET_URL}')",
        ""
    ]

    # 1. Resources Stub
    code.append("        # " + "="*40)
    code.append("        # SECTION: RESOURCES")
    code.append("        # " + "="*40)
    
    if not data['resources']:
        code.append("        # (No resources found)")
    
    for res in data['resources']:
        code.append(f"        # Resource: {res['name']}")
        code.append(f"        # await safe_read('{res['uri']}')")
        code.append("")

    # 2. Templates Stub
    code.append("        # " + "="*40)
    code.append("        # SECTION: TEMPLATES (Dynamic Resources)")
    code.append("        # " + "="*40)
    
    if not data['resource_templates']:
        code.append("        # (No templates found)")
    
    for tmpl in data['resource_templates']:
        # Try to extract variable names
        vars = re.findall(r'\{([^}]+)\}', tmpl['uri_template'])
        example_uri = tmpl['uri_template']
        for v in vars:
            example_uri = example_uri.replace(f"{{{v}}}", "value")
            
        code.append(f"        # Template: {tmpl['name']} ({tmpl['uri_template']})")
        code.append(f"        # await safe_read('{example_uri}')")
        code.append("")

    # 3. Tools Stub
    code.append("        # " + "="*40)
    code.append("        # SECTION: TOOLS")
    code.append("        # " + "="*40)
    
    if not data['tools']:
        code.append("        # (No tools found)")

    for tool in data['tools']:
        # Generate dummy arguments
        props = tool['schema'].get('properties', {})
        args_payload = {}
        for prop_name, prop_details in props.items():
            prop_type = prop_details.get('type', 'string')
            if prop_type == 'integer':
                args_payload[prop_name] = 0
            elif prop_type == 'boolean':
                args_payload[prop_name] = True
            else:
                args_payload[prop_name] = "TEST"
        
        args_json = json.dumps(args_payload)
        
        code.append(f"        # Tool: {tool['name']}")
        code.append(f"        # Desc: {tool.get('description', 'N/A')}")
        code.append(f"        # await safe_tool('{tool['name']}', {args_json})")
        code.append("")

    # Footer
    code.append("if __name__ == '__main__':")
    code.append("    asyncio.run(main())")

    with open(filename, 'w', encoding='utf-8') as f:
        f.write("\n".join(code))
    print(f"[+] Client stub generated: {filename}")


# --- Main Logic ---

async def map_server(url: str, output_format: str, output_file: str, stub_file: str):
    print(f"[*] Connecting to MCP Server: {url}")
    
    client = Client(url)
    
    server_map = {
        "target_url": url,
        "resources": [],
        "resource_templates": [],
        "tools": []
    }

    try:
        async with client:
            # 1. Enumerate and READ Resources
            print("[*] Enumerating & Reading Resources...")
            try:
                resources = await client.list_resources()
                for res in resources:
                    res_entry = {
                        "name": res.name,
                        "uri": res.uri,
                        "description": res.description.strip() if res.description else None,
                        "mimeType": res.mimeType
                    }
                    
                    print(f"    -> Reading: {res.name}")
                    try:
                        content_result = await client.read_resource(res.uri)
                        
                        text_content = ""
                        # Handle varied SDK return types
                        if hasattr(content_result, 'contents'):
                            for item in content_result.contents:
                                if hasattr(item, 'text') and item.text:
                                    text_content += item.text
                                elif hasattr(item, 'blob') and item.blob:
                                    text_content += f"[Binary Data: {len(item.blob)} bytes]"
                        else:
                            text_content = str(content_result)

                        # Truncate content
                        if len(text_content) > PREVIEW_LENGTH:
                            res_entry["content"] = text_content[:PREVIEW_LENGTH] + "... [TRUNCATED]"
                        else:
                            res_entry["content"] = text_content
                            
                    except Exception as read_err:
                        res_entry["error"] = str(read_err)
                    
                    server_map["resources"].append(res_entry)
            except Exception as e:
                print(f"[!] Failed to list resources: {e}")

            # 2. Enumerate Templates
            print("[*] Enumerating Templates...")
            try:
                templates = await client.list_resource_templates()
                for tmpl in templates:
                    server_map["resource_templates"].append({
                        "name": tmpl.name,
                        "uri_template": tmpl.uriTemplate,
                        "description": tmpl.description.strip() if tmpl.description else None
                    })
            except Exception as e:
                print(f"[!] Failed to list templates: {e}")

            # 3. Enumerate Tools
            print("[*] Enumerating Tools...")
            try:
                tools = await client.list_tools()
                for tool in tools:
                    server_map["tools"].append({
                        "name": tool.name,
                        "description": tool.description.strip() if tool.description else None,
                        "schema": tool.inputSchema
                    })
            except Exception as e:
                print(f"[!] Failed to list tools: {e}")

    except Exception as e:
        print(f"\n[CRITICAL] Connection failed: {e}")
        return

    # Generate Stub if requested
    if stub_file:
        generate_client_stub(server_map, stub_file)

    # Output Generation
    final_output = ""
    if output_format == 'json':
        final_output = json.dumps(server_map, indent=4)
    else:
        final_output = generate_markdown_tree(server_map)

    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(final_output)
        print(f"[+] Map saved to: {output_file}")
    else:
        print("\n" + "="*50)
        print(final_output)
        print("="*50)

def main():
    parser = argparse.ArgumentParser(description="MCP Server Mapper v4")
    parser.add_argument("url", help="Target MCP Server URL")
    parser.add_argument("-o", "--output", help="Output file path (Map)")
    parser.add_argument("-f", "--format", choices=['json', 'md'], default='md', help="Map format")
    parser.add_argument("-g", "--generate-stub", help="Generate a Python client stub")
    
    args = parser.parse_args()
    
    target = args.url
    if not target.startswith(("http://", "https://")):
        target = "http://" + target

    asyncio.run(map_server(target, args.format, args.output, args.generate_stub))

if __name__ == "__main__":
    main()