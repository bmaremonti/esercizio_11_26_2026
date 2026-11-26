#   1 - crea ordine
#   2 - aggiorna stato ordine
#   3 - annulla ordine

from queries.query_articoli import QueryArticoli

def crea_ordine():

    articoli = QueryArticoli()
    disponibili = articoli.get_disponibili()

    return disponibili

print(crea_ordine())