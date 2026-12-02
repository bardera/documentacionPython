from collections.abc import Sequence
# EJERCICIO: documentar código Python
#
# Tareas:
#   1. Añade type hints a todas las funciones y métodos.
#   2. Escribe un docstring estilo Google en el módulo, en cada función,
#      en cada clase y en cada método público.
#   3. Incluye una sección Example con doctest en al menos 3 funciones/métodos.
#   4. Comprueba tu trabajo:
#        - Pasa el ratón sobre una función en VS Code.
#        - python -c "import ejercicio; help(ejercicio.Alumno)"
#        - python -m doctest -v ejercicio.py


def calcular_media(notas:Sequence[float])-> float:
    """calcula la media de las notas
    
    Args:
        notas: lista de las notas del alumno
    
    Returns:
        Devuelve la media de las notas del alumno

    Example:
        >>> calcular_media([4.0,5.0,6.0])
        5.0
    """
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")
    return round(sum(notas) / len(notas), 2)


def es_aprobado(nota:float, minimo:float=5.0)->float:
    """calcular si el alumno ha aprobado

    Args:
        notas: lista de las nostas de un alumno
        minimo: el minimo de media que un alumno necesita para aprobar

    Returns:
        Devuelve si el alumno ha aprobado con un true or false

    Example:
        >>> es_aprobado(6.0,5.0)
        true
    """
    return nota >= minimo


def clasificar_nota(nota:float)->str:
    """clasifica la nota

    Args:
        nota: lista de las notas del alumno

    Returns:
        Devuelve el valor en String de la nota, si esta aprobada, suspensa, etc

    Example:
        >>> clasificar_nota(7.5)
        "Notable"
    
    """
    if not 0 <= nota <= 10:
        raise ValueError("La nota debe estar entre 0 y 10")
    if nota < 5:
        return "Suspenso"
    if nota < 7:
        return "Aprobado"
    if nota < 9:
        return "Notable"
    return "Sobresaliente"


class Alumno:
    """Representa a un alumno con sus notas

    Attributes:
        nombre: el nombre del alumno
        notas: notas del alumno

    Example:
        >>> alumno=Alumno("Ismael",[6.5,7.0,7.5])
        >>> alumno.agregar_nota(7)
        >>> alumno.media()
        7.0
    """
    def __init__(self, nombre, notas=None):
        """Crea un alumno

        Args:
            nombre: nombre del alumno
            notas: notas iniciales del alumno, si no se indican empieza sin notas
        
        """
        self.nombre = nombre
        self.notas = notas if notas is not None else []

    def agregar_nota(self, nota:float):
        """agrega las notas al alumno

        Args:
            notas: guarda la nota del alumno
        
        Raises:
            ValueError: si la nota no está entre 0 y 10

        Example:
            >>> agregar_nota(7.5)
        """
        if not 0 <= nota <= 10:
            raise ValueError("La nota debe estar entre 0 y 10")
        self.notas.append(nota)

    def media(self):
        """Calcula la media de las notas de un alumno
        
        Returns:
            Devuelve la media de las notas del alumno
        """
        return calcular_media(self.notas)

    def esta_aprobado(self):
        """Calcula si la media del alumno esta aprobado

        Returns:
            Devuelve true o false si el alumno esta aprobado o suspenso
        """
        return es_aprobado(self.media())


class Aula:
    """Representa a un alumno con sus notas
    
        Attributes:
            nombre: el nombre del alumno
            alumnos: guarda los alumnos del mismo aula
    
        Example:
            >>> aula1=Aula("DAM")
            >>> aula1.matricular("Ismael")
            >>> aula1.buscar_alumno("Ismael")
            "Ismael"
            >>> aula1.mejor_alumno()
            10
        """
    def __init__(self, nombre)-> None:
        """crea un aula

        Args:
            nombre: nombre del aula
            alumnos: alumnos en el aula
        
        """
        self.nombre = nombre
        self.alumnos = []

    def matricular(self, alumno: Alumno)->None:
        """matricula un alumno en un aula

        Args:
            alumno: alumno de un aula

        """
        self.alumnos.append(alumno)

    def buscar_alumno(self, nombre):
        """busca un alumno en un aula

        Args:
            nombre: nombre del alumno

        Example
            >>> buscar_alumno("Ismael")
            "Ismael"
        
        """
        for alumno in self.alumnos:
            if alumno.nombre.lower() == nombre.lower():
                return alumno
        return None

    def mejor_alumno(self):
        """busca al mejor alumno del aula

        Returns:
            Devuelve null si no hay alumnos registrados o el alumno y la media del alumno con media mas alta
        """
        if not self.alumnos:
            return None
        return max(self.alumnos, key=lambda alumno: alumno.media())