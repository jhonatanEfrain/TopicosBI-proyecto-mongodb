# TopicosBI - Proyecto MongoDB

Operaciones CRUD, índices y agregaciones con Python y MongoDB local.

## Requisitos

- Python 3
- MongoDB en `localhost:27017`
- Git

## Pasos rápidos (Windows PowerShell)

1. Clonar el repositorio:

```powershell
git clone https://github.com/jhonatanEfrain/TopicosBI-proyecto-mongodb.git
cd TopicosBI-proyecto-mongodb
```

2. Crear y activar el entorno virtual:

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

3. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

4. Crear un archivo `.env` en la raíz del proyecto:

```dotenv
MONGO_URI=mongodb://localhost:27017
MONGO_DB=biblioteca27
```

5. Probar la conexión:

```powershell
python notebook/connect.py
```

6. Insertar los datos (solo una vez, para no duplicarlos):

```powershell
python notebook/inserts.py
```
