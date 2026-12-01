from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_stazioni() -> dict[int, Stazione] | None:
        """
        Restituisce tutte le stazioni presenti nel database in un dizionario {id: Stazione}.
        """
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        result = {}
        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT id, nome, localita, altitudine, binari, attiva
                FROM stazione
            """
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=float(row["altitudine"]),
                    binari=int(row["binari"]),
                    attiva=int(row["attiva"]),
                )
                result[stazione.id] = stazione
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_fino_anno(year: int) -> list[tuple[int, int]] | None:
        """
        Restituisce le coppie (id_stazione1, id_stazione2) per le tratte con anno <= year.
        """
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        result = []
        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT id_stazione1, id_stazione2
                FROM tratta
                WHERE anno <= %s
                  AND id_stazione1 IS NOT NULL
                  AND id_stazione2 IS NOT NULL
                  AND id_stazione1 <> id_stazione2
            """
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                result.append((int(row["id_stazione1"]), int(row["id_stazione2"])))
        except Exception as e:
            print(f"Errore durante la query get_tratte_fino_anno: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


