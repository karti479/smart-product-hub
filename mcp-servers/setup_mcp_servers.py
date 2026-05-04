"""
MCP Server Setup and Management
Initialize and manage all MCP server integrations
"""

import asyncio
import logging
from servers import setup_mcp_servers, SlackMCPServer, NotionMCPServer, FileSystemMCPServer


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """Main setup function"""
    print("=" * 60)
    print("Smart Product Hub - MCP Server Setup")
    print("=" * 60)
    
    # Initialize servers
    servers = await setup_mcp_servers()
    
    print("\n✓ MCP Servers Initialized:")
    for name, server in servers.items():
        info = server.get_server_info()
        print(f"\n  {name.upper()}:")
        print(f"    - Status: {'Connected' if info['connected'] else 'Disconnected'}")
        print(f"    - Capabilities: {', '.join(info['capabilities'])}")
    
    # Test servers
    print("\n" + "=" * 60)
    print("Testing MCP Servers")
    print("=" * 60)
    
    # Test Slack
    slack = servers["slack"]
    slack_results = await slack.search_messages("product roadmap", ["#product"])
    print(f"\nSlack Search Results: {len(slack_results)} messages found")
    
    # Test Notion
    notion = servers["notion"]
    notion_results = await notion.search_pages("strategy")
    print(f"Notion Search Results: {len(notion_results)} pages found")
    
    # Test FileSystem
    fs = servers["filesystem"]
    fs_results = await fs.search_files("product", [".md", ".pdf"])
    print(f"FileSystem Search Results: {len(fs_results)} files found")
    
    print("\n" + "=" * 60)
    print("MCP Server Setup Complete!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
