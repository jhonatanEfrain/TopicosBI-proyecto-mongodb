# Ejemplos con el pipeline de agregación
from connect import db
libros = db.libros

# 1) Agrupar por autor y contar libros
pipeline = [
    {'$group': {'_id': '$autor', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]
for doc in libros.aggregate(pipeline):
    print(doc)

# 2) Unwind (desanidar arrays) y agrupar por categoría
pipeline = [
    {'$unwind': '$categorias'},
    {'$group': {'_id': '$categorias', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]
for doc in libros.aggregate(pipeline):
    print(doc)

# 3) $lookup para join con coleccion 'editores'
pipeline = [
    {'$lookup': {
        'from': 'editores',
        'localField': 'editor_id',
        'foreignField': '_id',
        'as': 'editor_info'
    }},
    {'$unwind': {'path': '$editor_info', 'preserveNullAndEmptyArrays': True}},
    {'$project': {'titulo':1, 'editor_info.nombre':1}}
]
for doc in libros.aggregate(pipeline):
    print(doc)
