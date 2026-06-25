import logging
from sqlalchemy import text
from core.database import engine

logger = logging.getLogger("src")

class PersonService:

    @staticmethod
    def get_all():
        logger.info("Fetching all persons from DB")
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT id, name, city, age, technology
                FROM person_records
                ORDER BY id
            """))
            data = [dict(row._mapping) for row in result]

        logger.info(f"Fetched {len(data)} records")
        return data

    @staticmethod
    def get_by_name(name: str):
        logger.info(f"Fetching persons with name: {name}")
        with engine.connect() as conn:
            result = conn.execute(
                text("""
                    SELECT id, name, city, age, technology
                    FROM person_records
                    WHERE name = :name
                """),
                {"name": name}
            )
            data = [dict(row._mapping) for row in result]
        logger.info(f"Fetched {len(data)} records with name: {name}")
        return data

    @staticmethod
    def create(person):
        logger.info(f"Creating a new person: {person}")
        with engine.begin() as conn:
            result = conn.execute(
                text("""
                    INSERT INTO person_records
                    (name, city, age, technology)
                    VALUES (:name, :city, :age, :technology)
                    RETURNING id
                """),
                person.model_dump()
            )
            person_id = result.scalar()
        logger.info(f"Created a new person with id: {person_id}")
        return person_id