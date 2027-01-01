import agate

import agatedbf  # noqa: F401


class TestDBF(agate.AgateTestCase):
    def setUp(self):
        self.table = agate.Table.from_csv('examples/testdbf_converted.csv')

    def test_preserve_character_codes(self):
        table = agate.Table.from_dbf(
            'examples/test.dbf', column_types={'CD111FP': agate.Text(), 'FUNCSTAT10': agate.Text()}
        )

        self.assertEqual(table.rows[0]['CD111FP'], '08')
        self.assertEqual(table.rows[0]['FUNCSTAT10'], 'N')
        self.assertEqual(table.rows[0]['ALAND10'], 71546663636)

    def test_from_dbf(self):
        table = agate.Table.from_dbf('examples/test.dbf')

        self.assertColumnNames(table, self.table.column_names)
        self.assertColumnTypes(table, [t.__class__ for t in self.table.column_types])
        self.assertRows(table, self.table.rows)
