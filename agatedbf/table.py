"""
This module contains the DBF extension to :class:`Table <agate.table.Table>`.
"""

import agate
from dbfread import DBF


def recfactory(items):
    return tuple(kv[1] for kv in items)


def from_dbf(cls, path, encoding=None, column_types=None):
    """
    Parse a DBF file.

    :param path:
        Path to an DBF file to load. Note that due to limitations of the
        dependency you can not pass a file handle. It must be a path.
    :param column_types:
        Column types passed to :class:`agate.Table`. For example, use
        :code:`column_types={'CD111FP': agate.Text()}` to keep leading
        zeros in district codes while inferring the other columns.
    """
    dbf = DBF(path, load=True, encoding=encoding, recfactory=recfactory)
    table = agate.Table(dbf.records, column_names=dbf.field_names, column_types=column_types)

    return table


agate.Table.from_dbf = classmethod(from_dbf)
