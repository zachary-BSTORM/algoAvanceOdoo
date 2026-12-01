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
