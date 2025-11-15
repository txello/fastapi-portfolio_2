def create_async_url(
    engine: str,
    host: str,
    port: int,
    db_name: str,
    user: str,
    password: str
) -> str:
    return f"{engine}://{user}:{password}@{host}:{port}/{db_name}"
