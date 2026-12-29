import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
from fixture_store_audit import audit_fixture_store
class HiddenTriggerTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def test_reference(self):self.assertTrue(schema_valid(self.db,2))
    def test_generated_column(self):
        self.db.execute("ALTER TABLE fixture_claims ADD COLUMN extra TEXT GENERATED ALWAYS AS (subject) VIRTUAL")
        self.assertFalse(schema_valid(self.db,2));self.assertEqual(audit_fixture_store(self.db)["state"],"schema-unavailable")
    def test_main_trigger(self):
        self.db.execute("CREATE TRIGGER extra AFTER INSERT ON fixture_claims BEGIN SELECT 1; END")
        self.assertFalse(schema_valid(self.db,2));self.db.execute("DROP TRIGGER extra");self.assertTrue(schema_valid(self.db,2))
    def test_temp_trigger(self):
        self.db.execute("CREATE TEMP TRIGGER extra AFTER INSERT ON main.fixture_claims BEGIN SELECT 1; END")
        self.assertFalse(schema_valid(self.db,2))
    def test_unrelated_trigger(self):
        self.db.execute("CREATE TABLE unrelated(x)");self.db.execute("CREATE TRIGGER extra AFTER INSERT ON unrelated BEGIN SELECT 1; END")
        self.assertTrue(schema_valid(self.db,2))
if __name__=="__main__":unittest.main()
