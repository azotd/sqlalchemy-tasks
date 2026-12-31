from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import selectinload

from models import Movie


# BEGIN (write your solution here)
def create_async_db_engine(db_url: str, echo: bool = False):
    return create_async_engine(db_url, echo=echo)


def create_async_session_factory(engine) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(engine, expire_on_commit=False)


async def get_all_movies(session: AsyncSession) -> list[str]:
    stmt = (
        select(Movie)
        .options(selectinload(Movie.director))
        .order_by(Movie.id.asc())
    )
    result = await session.scalars(stmt)
    movies = result.all()

    return [
        (
            f"{movie.title} by {movie.director.name}, "
            f"released on {movie.release_date}, "
            f"duration: {movie.duration} min, "
            f"genre: {movie.genre}, "
            f"rating: {movie.rating}"
        )
        for movie in movies
    ]
# END