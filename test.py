# from timeit import timeit

# emails_1 = [
#     "alice.martin@mail.be",
#     "bruno.dupont@mail.be",
#     "chloe.lambert@mail.be",
#     "david.leroy@mail.be",
#     "emma.janssens@mail.be",
#     "farid.benali@mail.be",
#     "bruno.dupont@mail.be",
# ]

# emails_2 = [
#     "alice.martin@mail.be",
#     "bruno.dupont@mail.be",
#     "chloe.lambert@mail.be",
#     "david.leroy@mail.be",
#     "emma.janssens@mail.be",
#     "farid.benali@mail.be",
#     "gaelle.peeters@mail.be",
#     "hugo.claes@mail.be",
#     "ines.mertens@mail.be",
#     "julien.dubois@mail.be",
#     "karima.elamrani@mail.be",
#     "lucas.willems@mail.be",
#     "manon.lefevre@mail.be",
#     "bruno.dupont@mail.be",
# ]


# def a_un_doublon_naif(emails):  # compare chaque inscrit à tous les autres
#     for i in range(len(emails)):
#         for j in range(i + 1, len(emails)):
#             if emails[i] == emails[j]:
#                 return True
#     return False


# def a_un_doublon_set(emails):  # retient ceux qu'elle a déjà vus
#     vus = set()
#     for email in emails:
#         if email in vus:
#             return True
#         vus.add(email)
#     return False


# result_naif = timeit(lambda: a_un_doublon_naif(emails_1), number=1000)
# result_set = timeit(lambda: a_un_doublon_set(emails_1), number=1000)

# result_naif_double = timeit(lambda: a_un_doublon_naif(emails_2), number=1000)
# result_set_double = timeit(lambda: a_un_doublon_set(emails_2), number=1000)


# print(f"Par appel naif simple: {result_naif / 50_000 * 1e6:.3f} µs")
# print(f"Par appel set simple : {result_set / 50_000 * 1e6:.3f} µs")

# print(f"Par appel  naif double: {result_naif_double / 50_000 * 1e6:.3f} µs")
# print(f"Par appel set double : {result_set_double / 50_000 * 1e6:.3f} µs")
import sys
from timeit import repeat

m = sys.monitoring

def compter_instructions(f, *args):
    compteur = 0

    def compter(code, offset):
        nonlocal compteur
        compteur += 1

    if m.get_tool(1):                 # l'outil est resté réservé : on le libère
        m.free_tool_id(1)
    m.use_tool_id(1, "compteur")
    m.register_callback(1, m.events.INSTRUCTION, compter)
    m.set_local_events(1, f.__code__, m.events.INSTRUCTION)
    try:
        f(*args)
    finally:                          # exécuté même si f plante : l'outil est toujours libéré
        m.set_local_events(1, f.__code__, 0)
        m.free_tool_id(1)
    return compteur

def tranche(liste):
    return liste[:100]

def tranche_2(liste):
    return liste[:]


for n in (10_000, 100_000, 1_000_000):
    liste = list(range(n))

    i1 = compter_instructions(tranche, liste)
    i2 = compter_instructions(tranche_2, liste)



    print(i1)
    print(i2)