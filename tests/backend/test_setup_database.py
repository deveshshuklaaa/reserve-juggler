"""The one-command setup must work on an empty database and be safe to repeat."""

import os

import pytest
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from app.persistence.models import OrganizerObservation
from app.setup_database import setup_database
from test_persistence import clean_database


def test_setup_refuses_a_database_that_would_lose_data():
    with pytest.raises(ValueError, match="PostgreSQL"):
        setup_database(create_engine("sqlite:///:memory:"))


@pytest.mark.skipif(not os.getenv("PERSISTENCE_TEST_DATABASE_URL"), reason="needs a PostgreSQL test database")
def test_setup_prepares_an_empty_database_and_can_be_repeated():
    with clean_database(os.environ["PERSISTENCE_TEST_DATABASE_URL"]) as engine:
        applied, rows = setup_database(engine)
        assert applied and rows == 8760
        assert setup_database(engine) == ((), 8760)
        with Session(engine) as session:
            assert session.scalar(select(func.count()).select_from(OrganizerObservation)) == 8760
