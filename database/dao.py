from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def read_all_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """
                    SELECT id, nome, localita, altitudine, binari, attiva
                    FROM stazione
                    ORDER BY id
                """
                cursor.execute(query)
                result = []
                for row in cursor:
                    result.append(Stazione(**row))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_tratte_by_year(year: int):
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """
                    SELECT id, id_stazione1, id_stazione2, distanza, tipo, durata, anno
                    FROM tratta
                    WHERE anno <= %s
                """
                cursor.execute(query, (year,))
                result = []
                for row in cursor:
                    result.append(Tratta(**row))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()


