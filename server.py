
import os
from fastmcp import FastMCP
from googleapiclient.discovery import build

mcp = FastMCP("YouTube")

def get_youtube():
    return build(
        "youtube", "v3",
        developerKey=os.environ["YOUTUBE_API_KEY"]
    )

@mcp.tool()
def search_videos(query: str):
    """Search YouTube videos."""
    result = get_youtube().search().list(
        q=query,
        part="snippet",
        type="video",
        maxResults=10
    ).execute()
    return result["items"]

@mcp.tool()
def channel_stats(channel_id: str):
    """Get YouTube channel statistics."""
    result = get_youtube().channels().list(
        id=channel_id,
        part="snippet,statistics"
    ).execute()
    return result["items"]

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000"))
    )
  
