from databases import Database
import sqlalchemy

db_url = 'sqlite:///sql.db'
database = Database(db_url)

engine = sqlalchemy.create_engine(
    db_url, connect_args={"check_same_thread": False}
)



