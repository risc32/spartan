import tinydb
import threading
from typing import Any, Optional, List, Dict, Union, Tuple
from contextlib import contextmanager
import logging
from datetime import datetime
import json

from spartan import Unilog

class SpartanTDBTable[Type]:
    def __init__(self, table: tinydb.database.Table):
        self.table = table

    def insert(self, key: str, value: Type):
        self.table.insert(key, json.dumps(value))
        pass

    def _tdb_insert(self, key: str, value: Any):
        self.db.insert(key, json.dumps(value))

class SpartanDB:
    def __init__(self, database: str, unilog: Unilog):
        """
        Initialize SpartanDB instance.

        Args:
            database: Database file path
        """
        if database.endswith('.json'):
            self.db = tinydb.TinyDB(database)
            self.insert = self._tdb_insert
        self.database = database
        self._lock = threading.RLock()
        self._connections = {}
        self._default_timeout = 30
        self.log = unilog.database
        #self.db.table("sjs").

    def close(self):
        pass



    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - close all connections."""
        self.close_all()

    def __del__(self):
        """Destructor - ensure connections are closed."""
        self.close_all()

