from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from models import Movie


# BEGIN (write your solution here)
def get_movies_with_directors(session: Session) -> list[Movie]:
    stmt = (
        select(Movie)
        .options(joinedload(Movie.director))
        .order_by(Movie.title.asc(), Movie.id.asc())
    )
    return list(session.scalars(stmt).unique().all())
# END