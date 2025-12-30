import json_repair, json

def parse_markdown_json(markdown_text: str) -> dict:
    """
    Parse JSON content from a markdown text.
    """
    try:
        data = json_repair.loads(markdown_text)
        return data
    except (ValueError, json.JSONDecodeError) as e:
        raise ValueError(f"Failed to parse JSON from markdown: {e}")