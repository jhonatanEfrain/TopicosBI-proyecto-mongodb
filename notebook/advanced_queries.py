# notebook/advanced_queries.py
from connect import db
libros = db.libros

# $and implícito
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}] } ):
    print(doc)
