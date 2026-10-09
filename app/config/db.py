from sqlalchemy import create_engine, MetaData

# Cadena de conexión para Psycopg 3
engine = create_engine("postgresql+psycopg://postgres:AP288338@localhost:5432/storedb")

meta = MetaData()

connection = engine.connect()
