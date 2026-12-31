from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Director, Movie


# BEGIN (write your solution here)
def get_movies_with_directors(session: Session) -> list[str]:
    stmt = (
        select(Movie, Director.name)
        .join(Director, Movie.director_id == Director.id)
        .order_by(Movie.title.asc(), Movie.id.asc())
    )
    rows = session.execute(stmt).all()
    return [
        (
            f"{movie.title} by {director_name}, "
            f"released on {movie.release_date}, "
            f"duration: {movie.duration} min, "
            f"genre: {movie.genre}, "
            f"rating: {movie.rating}"
        )
        for movie, director_name in rows
    ]
# END