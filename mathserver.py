from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Match")

@mcp.tool()
def add(a:int,b:int)->int:
    """_summary_ add two numbers"""
    return a+b



@mcp.tool()
def multiple(a:int,b:int)->int:
    """Multiply two numbers"""
    return a*b


if __name__ == "__main__":
    mcp.run(transport="stdio")   