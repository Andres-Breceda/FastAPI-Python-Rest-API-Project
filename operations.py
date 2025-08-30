import csv
from typing import Optional
from models import Task, TaskWithID, UpdateTask

DATABASE_FILENAME = "tasks.csv"

column_fields = ["id", "title", "description", "status"]

def read_all_tasks() -> list[TaskWithID]:                                        #### creamos una funcion para leer las tareas que hay dentro del csv
    with open(DATABASE_FILENAME, mode = "r", encoding = "utf-8") as cvsfile:
        reader = csv.DictReader(cvsfile,)
        rows = list(reader)
    return [TaskWithID(**row) for row in rows]

def read_task_by_id(task_id=int) -> Optional[TaskWithID]:                        #### Creamos una funcion que que lee las id de task
    with open(DATABASE_FILENAME, mode = "r", encoding = "utf-8") as cvsfile:
        reader = csv.DictReader(cvsfile,)                                        ### Lee el csv fila por fila y las convierte en diccionarios 
        row = list(reader)
        for row in reader:
            if int(row["id"]) == task_id:                                        ##convierte en entero cada id de cada diccionario y verifica di el valor task_id se encuentra dentro de las filas 
               return TaskWithID(**row) 

def get_next_id():                                                               ##Para escribir una nueva tarea en el csv necesitamos el ultimo id para que se asigne con la nueva tarea para eso
    try:                                                                         ## obtenemos el id maximo de todas las filas y la funcion devuelve eso + 1 
        with open(DATABASE_FILENAME, mode = "r", encoding = "utf-8") as cvsfile:
            reader = csv.DictReader(cvsfile)
            max_id = int(max(row["id"] for row in reader))
            return max_id + 1
    except(FileNotFoundError, ValueError):
        return 1
    
def write_task_into_csv(task:TaskWithID):
        with open(DATABASE_FILENAME, mode = "a", encoding = "utf-8", newline='') as cvsfile:
            writer = csv.DictWriter(cvsfile, fieldnames=column_fields, ) 
            writer.writerow(task.model_dump())
         
def create_task(task:Task) -> TaskWithID:                                        ### Creamos una funcion que crea una nueva tarea
    task_id = get_next_id()                                                      ### obtenemos el siguiente id 
    task_with_id = TaskWithID(id=task_id, **task.model_dump())                   ### creamos una nueva tarea con el id obtenido y los datos de la tarea que se pasa como argumento
    write_task_into_csv(task_with_id)                                            ### escribimos la nueva tarea en el csv
    return task_with_id                                                         ### devolvemos la nueva tarea creada
                                                                                ###.model_dump() convierte el objeto en un diccionario (dict) con todos los campos y valores.

def modify_task(id: int, task: dict) -> Optional[TaskWithID]:
    # Inicializa la variable que guardará la tarea modificada (None si no se encuentra)
    updated_task: Optional[TaskWithID] = None
    
    # Lee todas las tareas existentes desde el CSV o base de datos
    tasks = read_all_tasks()
    
    # Recorre todas las tareas junto con su índice
    for number, task_ in enumerate(tasks):
        # Busca la tarea que coincide con el ID proporcionado
        if task_.id == id:
            # Crea una copia de la tarea aplicando los cambios del diccionario `task`
            # Actualiza la lista de tareas y guarda la tarea modificada en `updated_task`
            tasks[number] = (updated_task) = task_.model_copy(update=task)
    
    # Abre el archivo CSV en modo escritura, borrando el contenido anterior
    with open(DATABASE_FILENAME, mode="w", newline="") as csvfile:
        # Crea un DictWriter para escribir diccionarios como filas en el CSV
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)
        
        # Escribe la primera fila con los nombres de las columnas
        writer.writeheader()
        
        # Escribe cada tarea en el CSV convirtiendo el objeto en diccionario
        for task in tasks:
            writer.writerow(task.model_dump())
    
    # Si se encontró y modificó la tarea, la devuelve
    if updated_task:
        return updated_task

def remove_task(id: int) -> bool:
    delete_task : Optional[Task] = None
    tasks = read_all_tasks()
    with open(DATABASE_FILENAME, mode="w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)
        writer.writeheader()
        for task in tasks:
            if task.id == id:
                delete_task = task
                continue
            writer.writerow(task.model_dump())

    if delete_task:
        dict_task_without_id = delete_task.model_dump()
        del dict_task_without_id["id"]
        return Task(**dict_task_without_id)