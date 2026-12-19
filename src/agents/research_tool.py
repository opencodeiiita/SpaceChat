#research_tool.py
#handles research, external data and information gathering

"""SpaceResearchTool wraps the project's existing research functions so the
planner or LLM agent can call them through a single object."""

try:
    from utils.space_apis import nasa_image_search as _nasa_image_search
    from utils.helpers import get_mission_details as _get_mission_details
except ImportError:  # pragma: no cover - alternate package layout
    from src.utils.space_apis import nasa_image_search as _nasa_image_search
    from src.utils.helpers import get_mission_details as _get_mission_details


class SpaceResearchTool:
    """Thin wrapper around the standalone research helpers.

    This class intentionally adds no new logic — it only exposes the
    existing ``nasa_image_search`` and ``get_mission_details`` functions
    as methods so agents can treat them as tools.
    """

    def __init__(self):
        pass

    def nasa_image_search(self, query: str) -> dict:
        return _nasa_image_search(query)

    def get_mission_details(self, name: str) -> dict:
        return _get_mission_details(name)
