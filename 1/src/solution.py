from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


# BEGIN (write your solution here)
def create_db_engine(
    db_url: str,
    echo: bool = False,
    pool_size: int = 5,
    max_overflow: int = 10,
) -> Engine:
    return create_engine(
        db_url,
        echo=echo,
        pool_size=pool_size,
        max_overflow=max_overflow,
    )
# END