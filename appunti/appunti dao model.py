class AppuntiDAOModel:
    """
    RIASSUNTO DAO → MODEL

    1) Dropdown:
       result.append(row["campo"])

    2) Nodi:
       result.append(Artist(**row))

    3) Archi come dizionari:
       result.append(row)

    4) Archi come tuple:
       result.append((row["idA"], row["idB"], row["peso"]))

    REGOLA:
    Se nel DAO restituisco dizionari, nel Model uso row["idA"].
    Se nel DAO restituisco tuple, nel Model uso for idA, idB, peso in coppie.
    """
    pass