"""mini_api - contoh REST API kecil memakai standard library Python + SQLite.

Contoh pemakaian:
    from mini_api import Buku, StorageBuku, buat_server

    server = buat_server(port=0)          # port acak, database di memori
    print(server.server_address)          # ('127.0.0.1', 51234)
"""

from .app import buat_server
from .models import Buku, DataTidakValid, validasi_buku
from .storage import StorageBuku

__version__ = "1.0.0"

__all__ = [
    "Buku",
    "DataTidakValid",
    "StorageBuku",
    "buat_server",
    "validasi_buku",
    "__version__",
]
