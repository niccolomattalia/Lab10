from database.DB_connect import DBConnect
from model.banca import Banca
from model.bonifico import Bonifico
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    def get_bonifici(self):
        cnx = DBConnect.get_connection()
        listaBonifici = []
        if cnx is None:
            print("Errore collegamento al database")
            return None

        cursor = cnx.cursor(dictionary = True)
        query = """SELECT * FROM bonifico"""

        try:
            cursor.execute(query)
            for row in cursor:
                bonifico = Bonifico(
                    id = row["id"],
                    id_banca = row["id_banca"],
                    codice_operazione = row["codice_operazione"],
                    id_filiale_origine = row["id_filiale_origine"],
                    id_filiale_destinazione = row["id_filiale_destinazione"],
                    data_disposizione = row["data_disposizione"],
                    commissione = row["commissione"],
                    data_accredito = row["data_accredito"],
                    importo = row["importo"]
                )
                listaBonifici.append(bonifico)


        except Exception as e:
            print(f"errore riscontrato durante la query {e}")
            return None


        finally:
            cursor.close()
            cnx.close()

        return listaBonifici



    def get_filiali(self):
        cnx = DBConnect.get_connection()
        listaFiliali = []
        if cnx is None:
            print("Errore collegamento al database")
            return None

        cursor = cnx.cursor(dictionary = True)
        query = """SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id = row["id"],
                    codice = row["codice"],
                    nome = row["nome"],
                    citta = row["citta"],
                    provincia = row["provincia"],
                    latitudine = row["latitudine"],
                    longitudine = row["longitudine"]
                )
                listaFiliali.append(filiale)

        except Exception as e:
            print("Errore esecuzione query")
            return None
        finally:
            cursor.close()
            cnx.close()

        return listaFiliali