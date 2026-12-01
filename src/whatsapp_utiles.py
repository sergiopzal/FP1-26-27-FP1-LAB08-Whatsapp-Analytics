from collections import namedtuple, Counter, defaultdict
from datetime import date

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    if mensajes == []:
        return None
    fecha1 = mensajes[0].fecha
    fecha2 = mensajes[-1].fecha
    return fecha1, fecha2


def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    m_filtrados = []
    for mensaje in mensajes:
        if (fecha_inicio == None or mensaje.fecha >= fecha_inicio) and (fecha_fin == None or mensaje.fecha <= fecha_fin):
            m_filtrados.append(mensaje)
    return m_filtrados




def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """
    m_usuario = []
    for m in mensajes:
        m_usuario.append(m.usuario)
    recuento_m_usuario = Counter(m_usuario)
    return recuento_m_usuario


def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """    
    m_hora = []
    for m in mensajes:
        m_hora.append(m.hora.hour)
    recuento_m_hora = Counter(m_hora)
    return recuento_m_hora
    
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    m_dia = []
    for m in mensajes:
        m_dia.append(DIAS_SEMANA[m.fecha.weekday()])
    recuento_m_dia = Counter(m_dia)
    return recuento_m_dia

def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    m_usuario = defaultdict(list)
    long_m_usuario = defaultdict(float)
    for m in mensajes:
        m_usuario[m.usuario].append(m.texto)
    for user,mensaje in m_usuario.items():
        longitud = 0
        for m in mensaje:
            longitud += len(m)
        long_m_usuario[user] = longitud/len(mensaje)
    return long_m_usuario


def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    lista_mensajes = []
    if mensajes == []:
        return None
    for m in mensajes:
        lista_mensajes.append(m.fecha)
    n_mensajes = Counter(lista_mensajes)
    comun = n_mensajes.most_common(1)
    return comun[0][0], comun[0][1]
    

def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve una lista de tuplas (palabra, recuento) con las n palabras más características de un usuario.
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más características a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista de n tuplas (palabra, recuento) ordenadas por recuento descendente.
    """
    palabras_frec_user = Counter()

    for m in mensajes:
        aux = []
        mensaje = m.texto.lower()
        mensaje = mensaje.split()
        for palabra in mensaje:
            if not palabra.isdigit():
                aux.append(palabra)
                counter_aux = Counter(aux)
        if m.usuario == usuario:
            res = palabras_frec_user + counter_aux
            palabras_frec_user = res
        else:
            res = palabras_frec_user - counter_aux
            palabras_frec_user = res

    return res.most_common(n)