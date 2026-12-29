import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
from fixture_store_audit import audit_fixture_store
class SchemaExtraTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def test_extra_unique_reject(self):
        self.db.execute("CREATE UNIQUE INDEX extra ON fixture_claims(subject)");self.assertFalse(schema_valid(self.db,2));self.assertEqual(audit_fixture_store(self.db)["state"],"schema-unavailable")
    def test_normal_index_allowed(self):
        self.db.execute("CREATE INDEX extra ON fixture_claims(subject)");self.assertTrue(schema_valid(self.db,2))
    def test_partial_unique_reject(self):
        self.db.execute("CREATE UNIQUE INDEX extra ON fixture_claims(subject) WHERE period='once'");self.assertFalse(schema_valid(self.db,2))
    def test_temp_shadow_reject(self):
        self.db.execute("CREATE TEMP TABLE FiXtUrE_ClAiMs(campaign TEXT)");self.assertFalse(schema_valid(self.db,2));self.assertEqual(audit_fixture_store(self.db)["state"],"schema-unavailable")
        self.db.execute("DROP TABLE temp.FiXtUrE_ClAiMs");self.assertTrue(schema_valid(self.db,2))
    def test_expression_unique_reject(self):
        self.db.execute("CREATE UNIQUE INDEX extra ON fixture_claims(lower(subject))");self.assertFalse(schema_valid(self.db,2))
if __name__=="__main__":unittest.main()
