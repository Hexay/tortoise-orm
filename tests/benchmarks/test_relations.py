import asyncio

from tests.testmodels import Event, UUIDFkRelatedModel, UUIDPkModel


def test_relations_values_related_m2m(benchmark, create_team_with_participants):
    loop = asyncio.get_event_loop()

    @benchmark
    def bench():
        async def _bench():
            await Event.all().values("participants__name")

        loop.run_until_complete(_bench())


def test_relations_prefetch_fk_distinct(benchmark, db):
    loop = asyncio.get_event_loop()

    async def _create():
        parents = [UUIDPkModel() for _ in range(1000)]
        await UUIDPkModel.bulk_create(parents)
        await UUIDFkRelatedModel.bulk_create([UUIDFkRelatedModel(model_id=p.id) for p in parents])

    loop.run_until_complete(_create())

    @benchmark
    def bench():
        async def _bench():
            await UUIDFkRelatedModel.all().prefetch_related("model")

        loop.run_until_complete(_bench())
