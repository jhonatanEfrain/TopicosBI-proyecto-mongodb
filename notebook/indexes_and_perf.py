
from connect import db

libros = db.libros
# Crear índice simple
libros.create_index('titulo')

# Índice compuesto
libros.create_index([('autor', 1), ('anio', -1)])

# Índice en array (multikey) — MongoDb lo crea automáticamente si indexas un campo array
libros.create_index('categorias')

# Índice único
libros.create_index('isbn', unique=True, sparse=True)

# Eliminar índice
libros.drop_index('titulo_1')

# Obtener índices
print(libros.index_information())
