import random;
from fastmcp import FastMCP

mcp = FastMCP(name="Demo server")

@mcp.tool()
def rollDice(n_dice: int = 1)->list[int]:
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.tool()
def add_numbers(a:float,b:float):
    return a+b

if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
