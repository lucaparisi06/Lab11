from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    def get_tratte(anno):
        cnx = DBConnect.get_connection()
        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                query = """select * 
                            from tratta 
                            where anno <= %s"""
                cursor.execute(query, (anno,))

                risultato = []
                for riga in cursor:
                    tratta = Tratta(riga['id'], riga['id_stazione1'], riga['id_stazione2'], riga['distanza'], riga['tipo'], riga['anno'])
                    risultato.append(tratta)
                return risultato
            finally:
                cursor.close()
        finally:
            cnx.close()

    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                query = """SELECT *
                           FROM stazione"""
                cursor.execute(query)

                risultato = []
                for riga in cursor:
                    stazione = Stazione(
                        riga['id'],
                        riga['nome'],
                        riga['localita'],
                        riga['altitudine'],
                        riga['binari'],
                        riga['attiva']
                    )
                    risultato.append(stazione)

                return risultato
            finally:
                cursor.close()
        finally:
            cnx.close()
