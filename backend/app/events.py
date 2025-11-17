from sqlalchemy import create_engine, Column, Integer, String, JSON, DateTime, Table, MetaData
from datetime import datetime
import os

DB_URL = os.getenv("DATABASE_URL", "sqlite:///./events.db")
engine = create_engine(DB_URL, connect_args={"check_same_thread": False} if DB_URL.startswith("sqlite") else {})
meta = MetaData()

events = Table(
    'events', meta,
    Column('id', Integer, primary_key=True),
    Column('event_name', String),
    Column('ts', DateTime),
    Column('url', String),
    Column('user_agent', String),
    Column('payload', JSON)
)

if not engine.dialect.has_table(engine, "events"):
    meta.create_all(engine)

def ingest_event(event_dict):
    ins = events.insert().values(
        event_name=event_dict['event_name'],
        ts=datetime.fromisoformat(event_dict['ts']),
        url=event_dict['url'],
        user_agent=event_dict['user_agent'],
        payload=event_dict.get('payload', {})
    )
    conn = engine.connect()
    res = conn.execute(ins)
    inserted_id = res.inserted_primary_key[0]
    conn.close()
    return inserted_id

def get_event(event_id):
    conn = engine.connect()
    sel = events.select().where(events.c.id==event_id)
    r = conn.execute(sel).fetchone()
    conn.close()
    return dict(r) if r else None
