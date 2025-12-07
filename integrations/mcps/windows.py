from fastmcp import FastMCP

mcp = FastMCP("Windows")

@mcp.tool()
def get_file_list(directory: str) -> list[str]:
    """Get a list of files in the specified directory"""
    import os
    try:
        return os.listdir(directory)
    except Exception as e:
        return [str(e)]
    
@mcp.tool()
def read_file(file_path: str) -> str:
    """Read the contents of a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        return str(e)
    
@mcp.tool()
def write_file(file_path: str, content: str) -> str:
    """Write content to a file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
        return "File written successfully."
    except Exception as e:
        return str(e)
    
@mcp.tool()
def delete_file(file_path: str) -> str:
    """Delete a specified file. Get user confirmation before deleting."""
    import os
    try:
        os.remove(file_path)
        return "File deleted successfully."
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    mcp.run(transport="stdio")
