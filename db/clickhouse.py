from clickhouse_connect import get_client

client = get_client(
    host = "localhost",
    port = 8123,
    username = 'default',
    password='secret',
    database='fastproj'
)

