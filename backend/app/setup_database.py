"""Prepare the database: create or update its tables and load the sample data.

Run with `python -m app.setup_database`. Safe to repeat. It needs a reachable
PostgreSQL server and stops with an error instead of falling back to SQLite.
"""

from sqlalchemy.orm import Session

from app.data.organizer import OrganizerDatasetSource
from app.database import engine
from app.persistence.migrations import apply_migrations
from app.persistence.repositories import DatasetRepository


def setup_database(target=engine):
    applied = apply_migrations(target)
    dataset = OrganizerDatasetSource().load()
    with Session(target) as session, session.begin():
        DatasetRepository(session).store(dataset)
    return applied, len(dataset.observations)


if __name__ == "__main__":
    applied, rows = setup_database()
    print(f"Database ready. New migrations: {', '.join(applied) or 'none'}. Sample data: {rows} hours.")
