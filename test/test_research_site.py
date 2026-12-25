from sqlalchemy.exc import IntegrityError

from application.database import db_session
from application.models import ResearchNetwork, ResearchSite
from test.base_test_case import BaseTestCase
from test.db import engine
from test.mock_objects import MockObjects


class TestResearchSite(BaseTestCase):

    def setUp(self):
        """
        Setup database sessions and connections
        """
        self.connection = engine.connect()

        self.transaction = self.connection.begin()

        db_session.configure(bind=self.connection, join_transaction_mode="create_savepoint")

        self.mock_objects = MockObjects(db_session=db_session)

    def tearDown(self):
        """
        Close database sessions and connections
        """
        db_session.remove()

        # rollback - everything that happened with the session above
        # (including calls to commit()) is rolled back.
        self.transaction.rollback()

        self.connection.close()

    def test_create_research_site_and_its_related_entities(self):
        sites_count = db_session.query(ResearchSite).count()
        assert sites_count == 0

        with self.app.app_context():
            site = self.mock_objects.create_mock_research_site()
            site_from_db = db_session.query(ResearchSite).first()

            assert site_from_db.name == site.name
            assert len(site_from_db.networks) == 2
    
    def test_delete_research_site_will_delete_also_related_entities(self):
        with self.app.app_context():
            site = self.mock_objects.create_mock_research_site()
            db_session.delete(site)
            db_session.commit()

            assert db_session.query(ResearchSite).count() == 0
            assert db_session.query(ResearchNetwork).count() == 0

    def test_research_site_required_fields(self):
        required_fields = ["name", "description", "scientific_purpose", "established_at"]

        for field in required_fields:
            with self.subTest(field=field), self.app.app_context(), self.assertRaises(IntegrityError):
                site = self.mock_objects.create_mock_research_site(commit=False)
                assert db_session.query(ResearchSite).count() == 0

                setattr(site, field, None)
                db_session.add(site)
                db_session.commit()
