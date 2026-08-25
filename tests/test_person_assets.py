import json

import httpx
import pytest
import respx

from immich_mcp_server.immich_client import ImmichClient


@pytest.mark.asyncio
@respx.mock
async def test_list_person_assets_uses_stable_person_ids_filter():
    client = ImmichClient(base_url="https://immich.example", api_key="test-key")
    route = respx.post("https://immich.example/api/search/metadata").mock(
        return_value=httpx.Response(
            200,
            json={
                "assets": {"total": 1, "items": [{"id": "asset-1"}]},
                "albums": {"total": 0, "items": []},
            },
        )
    )

    result = await client.list_person_assets("person-123", page=2, size=25)

    assert result["assets"]["items"] == [{"id": "asset-1"}]
    assert route.called
    assert json.loads(route.calls[0].request.content) == {
        "personIds": ["person-123"],
        "page": 2,
        "size": 25,
        "withPeople": True,
    }
