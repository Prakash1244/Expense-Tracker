from app.database.database import check_connection
import pytest

@pytest.mark.asyncio(loop_scope="session")
async def test_check_connection():

    result = await check_connection()

    assert result == 'Connected Successfully'