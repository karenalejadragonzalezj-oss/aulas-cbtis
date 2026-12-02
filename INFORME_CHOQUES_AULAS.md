# Planteamiento del problema: choques de turnos y asignación de aulas

**CBTis 234, Nuevo Laredo, Tamaulipas**  
**Periodo:** agosto de 2026 – enero de 2027  
**Proyecto:** aplicación web para consultar horarios y apoyar la asignación de aulas  
**Documento:** planteamiento, descripción de la página y código principal

> **Nota sobre los datos:** las cifras de grupos, aulas y choques de las secciones siguientes corresponden al análisis proporcionado para este documento. Conviene anexar o citar el archivo de horarios y confirmar los resultados con la dirección antes de presentar el informe como medición oficial.

## 1. Contexto

El plantel opera con dos turnos. El turno matutino imparte clases de 7:00 a 14:10 horas y el turno vespertino de 12:30 a 19:40 horas. Entre ambos turnos existe un **empalme de 1 hora con 40 minutos**, de 12:30 a 14:10, durante el cual grupos de ambos turnos pueden tener clase al mismo tiempo.

De acuerdo con los horarios publicados para este periodo, el plantel atiende **40 grupos** de primero, tercero y quinto semestre: 23 en el turno matutino y 17 en el vespertino. Se reportan **24 aulas**, además de espacios especiales como el laboratorio C1, el taller de dibujo y la sala de cómputo. Las especialidades son Administración de Recursos Humanos, Programación, Ciberseguridad (solo matutino), Construcción y Electrónica.

## 2. Descripción del problema

Cada grupo tiene un aula asignada. En el turno vespertino, 15 de los 17 grupos utilizan el aula de un grupo matutino. Durante el empalme, el grupo vespertino puede llegar cuando el grupo matutino todavía ocupa ese salón y quedarse sin espacio disponible.

Los horarios se encuentran en documentos separados, uno por grupo, y no existe una vista general que permita consultar la ocupación de todas las aulas por día y bloque. Por esta razón, los posibles choques pueden detectarse hasta que ya ocurrieron.

## 3. Datos que respaldan el problema

Se consolidaron los horarios de los 40 grupos en una base de datos y se revisó la ocupación de aulas entre las 11:40 y las 14:10 horas. Según el análisis proporcionado, los resultados son:

- **No faltan aulas en total.** En el momento de mayor demanda hay 21 grupos que necesitan salón al mismo tiempo y existen 24 aulas. Al contar también laboratorios y talleres como espacios utilizables, el máximo reportado es 23. El análisis concluye que quedan al menos 3 espacios libres.
- **Sí hay choques por la asignación fija.** Se reportaron 9 casos durante la semana en los que un grupo vespertino y uno matutino tienen clase a la vez en la misma aula. El caso más repetido es 5A de Construcción vespertino con 3BM de Recursos Humanos en el aula 5L, con coincidencias cinco veces por semana, una de ellas desde las 11:40.
- **Los casos reportados podrían resolverse reasignando espacios.** En cada uno de los 9 casos se encontraron al menos 4 aulas libres en ese horario, según el análisis proporcionado.
- **Hay ajustes manuales parciales.** En primer semestre vespertino, 4 de los 7 grupos no tienen clase antes de las 14:10, lo cual podría indicar que se intenta reducir el empalme manualmente. Esta interpretación debe confirmarse con el personal responsable.

## 4. Causas identificadas

- Asignación de aula fija por grupo, sin comprobar la disponibilidad del salón en cada bloque.
- Horarios dispersos en archivos separados, sin una vista general de ocupación.
- Bloques de distintas duraciones y huecos diferentes entre grupos, lo que dificulta revisar los conflictos manualmente.
- Falta de un mecanismo de aviso para detectar un choque antes de que ocurra.

## 5. Consecuencias

Según observaciones del alumnado, algunos grupos vespertinos llegan y no encuentran disponible el salón asignado. Esto puede ocasionar pérdida de tiempo de clase mientras se busca otro espacio, interrupciones a grupos matutinos que todavía están en clase y desorden en el uso de las instalaciones.

*Estas consecuencias provienen de observaciones directas del alumnado y están pendientes de medirse de manera sistemática.*

## 6. Planteamiento del problema

**¿Cómo puede el plantel saber, en cada bloque de clase, qué aulas están libres y asignarlas sin que se empalmen los grupos de ambos turnos?**

## 7. Propuesta de solución

Desarrollar una **aplicación web de gestión y consulta de aulas** que registre cada clase como un bloque con grupo, aula, día y hora. La propuesta contempla:

- Consultar horarios por grupo, aula, materia y día.
- Consultar la ocupación de aulas en un día seleccionado.
- Detectar posibles cruces cuando dos bloques coinciden en la misma aula, día y horario.
- En una etapa posterior, sugerir aulas libres y generar reportes para apoyar las decisiones de la dirección.

La aplicación actual muestra los horarios y detecta cruces del día actual al cargar la página. **Todavía no reasigna grupos ni recomienda automáticamente un aula alternativa.** Esa función se plantea como una mejora futura.

Los usuarios previstos son personal administrador (dirección o prefectura), docentes y alumnos. Se estima inicialmente una carga baja, de decenas de usuarios simultáneos; esta estimación debe validarse antes de definir el servidor definitivo.

## 8. Objetivos

### Objetivo general

Diseñar una aplicación web que permita consultar la asignación de aulas por bloque de clase y apoyar la prevención de choques entre los turnos matutino y vespertino.

### Objetivos específicos

- Consolidar los horarios de los 40 grupos en una base de datos única.
- Identificar automáticamente los empalmes de aula entre grupos.
- Mostrar la ocupación de las aulas por día y franja horaria.
- Sentar las bases para proponer reasignaciones que eliminen los choques detectados.

## 9. Alcance y limitaciones

La aplicación no modifica los horarios oficiales de entrada y salida de los turnos, porque esa decisión corresponde a la dirección. El sistema organiza y presenta los datos disponibles para ayudar a identificar conflictos y aprovechar mejor los espacios.

Los datos pueden cambiar durante el semestre; por ello, los horarios importados deben mantenerse actualizados. Según los supuestos del análisis inicial, el laboratorio C1, el taller de dibujo, la sala de cómputo y la activación física no se contaron como aulas ordinarias. La disponibilidad real y las restricciones de uso de cada espacio deben confirmarse con el plantel.

La vista de cruces se actualiza al consultar o recargar la página, utilizando el día local del servidor. No es una actualización instantánea mediante notificaciones automáticas. De lunes a viernes filtra los bloques del día correspondiente; durante sábado y domingo no presenta cruces de la semana.

## 10. Observaciones sobre los datos

- El aula 10 aparece asignada a dos grupos vespertinos (5B de Recursos Humanos y 5A de Programación), y también a 5AM de Programación en la mañana. Es probable que exista un error de captura; debe verificarse con la dirección antes de corregir los registros.
- Antes de tomar decisiones, se recomienda contrastar los resultados con el archivo fuente y validar las aulas especiales que pueden utilizarse como espacios alternativos.

## 11. Descripción de la página web

La página principal funciona como un panel de consulta. La interfaz incluye:

1. **Barra superior:** identificación del CBTis 234 y accesos a Administración y Ocupación.
2. **Encabezado:** nombre de la aplicación y periodo escolar.
3. **Tarjetas de resumen:** cantidad de grupos, aulas/espacios y posibles cruces detectados para hoy.
4. **Tabla de bloques:** presenta día, horario, grupo, aula y materia. Incluye filtros por texto, grupo, aula y día, además de paginación.
5. **Panel “Posibles cruces”:** indica el día actual y enumera los bloques que se traslapan en una misma aula. Si no encuentra conflictos para hoy, lo informa.
6. **Descarga de Excel:** permite exportar los horarios registrados.

La página también ofrece una vista de ocupación por día y una página de detalle por grupo. El diseño se adapta a pantallas pequeñas y grandes.

**Rutas principales:**

| Dirección | Función |
|---|---|
| `/` | Panel principal, filtros y cruces del día actual |
| `/ocupacion/` | Vista de ocupación de aulas por día y filtros |
| `/grupo/<id>/` | Horario detallado de un grupo |
| `/exportar-excel/` | Descarga del horario en formato Excel |
| `/admin/` | Administración de aulas, grupos y bloques |

## 12. Código principal de la aplicación

El proyecto está desarrollado con Django y organiza la información en tres entidades: aulas, grupos y bloques de horario. El modelo de bloque guarda el día como número de lunes a viernes, junto con sus horas de inicio y fin.

### 12.1 Modelo de datos

Fragmento representativo de `horarios/models.py`:

```python
class Bloque(models.Model):
    DIAS = [
        (0, "Lunes"),
        (1, "Martes"),
        (2, "Miércoles"),
        (3, "Jueves"),
        (4, "Viernes"),
    ]

    grupo = models.ForeignKey(Grupo, on_delete=models.CASCADE, related_name="bloques")
    aula = models.ForeignKey(Aula, on_delete=models.PROTECT, related_name="bloques")
    dia = models.PositiveSmallIntegerField(choices=DIAS)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    materia = models.CharField(max_length=200)
```

### 12.2 Detección de cruces del día actual

La vista principal obtiene la fecha local configurada en Django. `weekday()` devuelve 0 para lunes y 4 para viernes; si es fin de semana, la consulta de bloques queda vacía. Después agrupa los bloques por aula y día, los ordena por hora y compara sus intervalos.

Fragmento representativo de `horarios/views.py`:

```python
hoy = timezone.localdate()
dia_actual = hoy.weekday()
bloques_hoy = Bloque.objects.select_related("grupo", "aula")

if dia_actual in range(5):
    bloques_hoy = bloques_hoy.filter(dia=dia_actual)
else:
    bloques_hoy = bloques_hoy.none()

ocupaciones = defaultdict(list)
for bloque in bloques_hoy:
    ocupaciones[(bloque.aula_id, bloque.dia)].append(bloque)

choques = []
for lista in ocupaciones.values():
    lista.sort(key=lambda bloque: (bloque.hora_inicio, bloque.hora_fin))
    for indice, primero in enumerate(lista):
        for segundo in lista[indice + 1:]:
            if segundo.hora_inicio >= primero.hora_fin:
                break
            if primero.hora_inicio < segundo.hora_fin:
                choques.append((primero, segundo))
```

Dos bloques se consideran en conflicto cuando corresponden a la misma aula y día y sus intervalos de tiempo se traslapan. El resultado se limita a los 12 primeros elementos para presentarlo en el panel.

### 12.3 Presentación de los cruces

Fragmento de `horarios/templates/horarios/inicio.html`:

```django
<h2>Posibles cruces · {{ hoy|date:"l"|capfirst }}</h2>
<p>Dos grupos programados hoy en la misma aula y horario</p>

{% if choques %}
  {% for primero, segundo in choques %}
    <div>
      {{ primero.get_dia_display }} ·
      {{ primero.hora_inicio|time:"H:i" }}–{{ primero.hora_fin|time:"H:i" }}
      Aula {{ primero.aula.nombre }}
      {{ primero.grupo.nombre }} · {{ primero.materia }}
      {{ segundo.grupo.nombre }} · {{ segundo.materia }}
    </div>
  {% endfor %}
{% else %}
  <p>No se detectaron cruces de aula para hoy.</p>
{% endif %}
```

### 12.4 Rutas y administración

Las direcciones de la página se conectan con las vistas desde `config/urls.py`. El sitio también utiliza el panel administrativo de Django para registrar y revisar aulas, grupos y bloques de horario. La importación inicial de datos se realiza desde un archivo Excel mediante el comando de administración del proyecto.

## 13. Requisitos de software

### Desarrollo y ejecución actual

- Sistema operativo compatible con Python y Django, como Windows o Linux.
- Python 3.14.7 en el entorno de desarrollo actual.
- Django 6.1.3.
- SQLite para la base de datos del proyecto actual.
- openpyxl 3.1.5 para leer y generar archivos Excel.
- Navegador web actualizado para consultar la aplicación.
- Visual Studio Code es recomendable para editar el proyecto, pero no es requisito para los usuarios finales.

### Recomendaciones para publicación

Para una prueba dentro del plantel puede usarse un servidor conectado a la red local. Antes de publicar el servicio para uso real se recomienda configurar `DEBUG = False`, definir hosts permitidos, proteger credenciales, realizar copias de seguridad y habilitar HTTPS si se accede desde una red externa. Si aumenta el número de usuarios o se necesita operación multiusuario más robusta, se debe evaluar sustituir SQLite por una base de datos como PostgreSQL.

## 14. Requisitos de hardware estimados

Los siguientes valores son una **estimación inicial para una carga baja** y no sustituyen una prueba de rendimiento ni una cotización del equipo:

| Componente | Requisito inicial sugerido |
|---|---|
| Servidor para prueba local | Procesador de 2 núcleos, 4 GB de RAM y al menos 10 GB libres para sistema, aplicación, base de datos y respaldos iniciales |
| Equipo de desarrollo | Procesador de 2 núcleos, 8 GB de RAM recomendados y espacio para Python, editor y archivos del proyecto |
| Dispositivo cliente | Computadora, tableta o teléfono con navegador actualizado y conexión a la red |
| Red del plantel | Red local Wi-Fi o cableada con cobertura suficiente en las áreas donde se consultarán los horarios |
| Respaldo | Medio de almacenamiento separado para copias periódicas de la base de datos y del archivo fuente de horarios |

El dimensionamiento final debe considerar cuántos usuarios consultarán el sistema simultáneamente, si habrá acceso desde fuera del plantel, la frecuencia de actualización de los horarios y la política institucional de respaldo.

## 15. Instalación y configuración del entorno productivo

### 15.1 Alternativa cuando el plantel no dispone de servidor

La aplicación no es un programa de escritorio y no requiere un instalador `.exe`: es una aplicación web desarrollada con Django. Por lo tanto, se instala en un servidor y las personas la utilizan desde un navegador. Si el plantel no cuenta con un servidor propio, se puede contratar o solicitar autorización para usar un servicio de alojamiento en la nube. Esta opción evita comprar y mantener un equipo servidor dentro de la escuela.

Para este proyecto se propone evaluar **Render** como alternativa de publicación, porque la configuración actual contempla su nombre de dominio y las dependencias incluyen Gunicorn, WhiteNoise y conexión a PostgreSQL. La propuesta no significa que la aplicación ya esté publicada ni que el plantel haya aprobado el uso del servicio. Antes de continuar, la dirección o el responsable del proyecto debe autorizar el alojamiento externo, revisar costos, límites, ubicación y respaldo de los datos, y confirmar que la política escolar permite almacenar los horarios allí. No deben subirse datos personales o información institucional sin autorización.

### 15.2 Procedimiento propuesto

1. **Preparar el código.** Revisar que el proyecto funcione localmente, que las migraciones estén incluidas y que el archivo Excel de horarios esté validado. Guardar el código en un repositorio privado de GitHub u otro proveedor compatible, sin incluir contraseñas, claves secretas ni archivos de datos que no deban compartirse.
2. **Crear los recursos de alojamiento.** Con autorización, crear una aplicación web en el proveedor elegido y una base de datos PostgreSQL administrada. Para uso institucional, seleccionar un plan que no suspenda el servicio de manera inconveniente y que ofrezca almacenamiento persistente y una política de respaldos adecuada. Los planes, precios y límites cambian, así que deben verificarse al momento de contratar.
3. **Conectar el repositorio y configurar el despliegue.** En el servicio web, conectar el repositorio del proyecto. Usar como comando de instalación `pip install -r requirements.txt && python manage.py collectstatic --noinput` y como comando de inicio `python manage.py migrate && gunicorn config.wsgi:application`. Si el proveedor ofrece una fase separada de predespliegue, ejecutar allí las migraciones y dejar el comando de inicio únicamente con Gunicorn.
4. **Configurar variables privadas.** En el panel del proveedor, definir `DJANGO_SECRET_KEY` con un valor nuevo, aleatorio y confidencial; `DJANGO_DEBUG=False`; `DJANGO_ALLOWED_HOSTS` con el dominio asignado; y `DATABASE_URL` con la conexión privada de PostgreSQL. No escribir credenciales directamente en el código ni en el repositorio. La configuración de Django reconoce `RENDER_EXTERNAL_HOSTNAME` cuando se usa Render.
5. **Cargar y verificar la información.** Desde la consola del servicio, crear una cuenta administradora con `python manage.py createsuperuser`. Transferir el Excel validado mediante un mecanismo privado y ejecutar `python manage.py importar_excel nombre_del_archivo.xlsx`. Después, comprobar las páginas principales, filtros, exportación de Excel y administración. El comando de importación actual elimina los bloques, grupos y aulas existentes antes de importar; por ello, debe ejecutarse solo para la carga inicial o después de hacer un respaldo y confirmar que se desea reemplazar los datos.
6. **Entregar el acceso.** Compartir con los usuarios autorizados el enlace HTTPS asignado por el proveedor o un dominio institucional, junto con instrucciones de uso. Probar el acceso desde un teléfono y una computadora, y desde una conexión externa si ese es el alcance aprobado.
7. **Mantener el servicio.** Designar a una persona responsable de actualizar horarios, revisar errores, renovar credenciales cuando corresponda y comprobar periódicamente los respaldos de la base de datos. Establecer quién puede usar `/admin/` y no compartir la cuenta administradora.

### 15.3 Validación y evidencia de instalación

La instalación solo puede reportarse como realizada después de completar el despliegue en una cuenta autorizada y probar el enlace publicado. Para documentarla, anexar: proveedor y tipo de plan elegidos; fecha de despliegue; dominio público (sin incluir credenciales); evidencia de las variables configuradas ocultando sus valores secretos; captura de la página principal; resultado de las pruebas; y responsable de los respaldos. Si no se cuenta con autorización, cuenta o presupuesto, se debe registrar como **propuesta de despliegue pendiente**, no como una instalación completada.

**Estado al elaborar este documento:** el proyecto cuenta con configuración y dependencias que permiten preparar un despliegue, pero no se ha confirmado un servidor escolar ni se documenta aquí una publicación real en la nube. Por tanto, la instalación productiva queda pendiente de autorización, elección del proveedor y ejecución de las pruebas anteriores.

## 16. Pruebas realizadas

Se añadieron pruebas automatizadas para comprobar que la vista principal muestra únicamente los cruces del día actual y que no muestra cruces en fin de semana. En la ejecución de validación del proyecto, las dos pruebas de la aplicación pasaron correctamente.

## 17. Conclusión

El problema descrito no parece deberse únicamente a una falta total de aulas, sino a la asignación fija y a la falta de una herramienta común para revisar su disponibilidad por bloque. La aplicación ya centraliza los horarios y permite consultar la ocupación, además de señalar posibles cruces del día. Como siguientes pasos se propone validar las cifras con la dirección, corregir posibles errores de captura, medir la demanda real y desarrollar la recomendación automática de aulas alternativas.

## Referencias al código del proyecto

- Modelos de datos: [horarios/models.py](horarios/models.py)
- Vista principal y detección de cruces: [horarios/views.py](horarios/views.py)
- Página principal: [horarios/templates/horarios/inicio.html](horarios/templates/horarios/inicio.html)
- Direcciones web: [config/urls.py](config/urls.py)
- Importación desde Excel: [horarios/management/commands/importar_excel.py](horarios/management/commands/importar_excel.py)
- Pruebas de cruces diarios: [horarios/tests.py](horarios/tests.py)

## 18. Manual técnico de la aplicación

### 18.1 Propósito del manual

Este manual proporciona la información necesaria para instalar, configurar, mantener y modificar la aplicación web de consulta de horarios y ocupación de aulas del CBTis 234. Está dirigido a personas con conocimientos básicos de desarrollo web, Django y administración de servidores.

### 18.2 Arquitectura y tecnologías

La aplicación utiliza una arquitectura cliente-servidor basada en el patrón de desarrollo de Django:

- **Servidor web:** Django, Gunicorn y el servidor de aplicaciones configurado por el proveedor de alojamiento.
- **Lenguajes:** Python para la lógica del servidor, HTML y Django Template Language para las páginas, y CSS para la presentación.
- **Base de datos:** SQLite en el entorno local y PostgreSQL como opción para producción.
- **Archivos:** openpyxl permite importar y exportar información en formato Excel.
- **Interfaz:** navegador web compatible con tecnologías HTML, CSS y JavaScript.
- **Archivos principales:**
  - `config/`: contiene la configuración general del proyecto y las rutas principales.
  - `horarios/models.py`: define aulas, grupos y bloques de horario.
  - `horarios/views.py`: contiene las consultas, filtros, cruces y exportación.
  - `horarios/templates/horarios/`: contiene las páginas HTML.
  - `horarios/management/commands/importar_excel.py`: importa los datos desde Excel.
  - `horarios/tests.py`: contiene las pruebas automatizadas.

### 18.3 Instalación en un equipo de desarrollo

1. Instalar Python 3.14 o una versión compatible con el proyecto.
2. Abrir una terminal en la carpeta `aulas-cbtis`.
3. Crear el entorno virtual:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

4. Instalar las dependencias:

```powershell
pip install -r requirements.txt
```

5. Ejecutar las migraciones:

```powershell
python manage.py migrate
```
6. Importar los horarios, si se cuenta con el archivo Excel autorizado:

```powershell
python manage.py importar_excel nombre_del_archivo.xlsx
```

7. Iniciar el servidor de desarrollo:

```powershell
python manage.py runserver
```

8. Abrir `http://127.0.0.1:8000/` en el navegador.

Antes de ejecutar la importación, se debe hacer una copia de respaldo. El comando borra los bloques, grupos y aulas existentes antes de cargar los nuevos datos.

### 18.4 Modelo de datos

| Entidad | Información almacenada | Relación |
|---|---|---|
| Aula | Nombre y tipo de espacio | Puede tener grupos y bloques asignados |
| Grupo | Nombre, semestre, especialidad, turno y aula fija | Tiene varios bloques |
| Bloque | Grupo, aula, día, hora de inicio y fin, y materia | Pertenece a un grupo y a un aula |

Las reglas principales son:

- Un nombre de aula o grupo no puede repetirse.
- Un bloque no puede existir sin su grupo y su aula.
- Los días disponibles son lunes, martes, miércoles, jueves y viernes.
- Los nombres de las aulas especiales deben coincidir con los valores del comando de importación.

### 18.5 Lógica de detección de choques

La vista principal obtiene la fecha local del servidor y determina el número del día de lunes a viernes. Después:

1. Consulta los bloques correspondientes al día actual.
2. Agrupa los bloques por aula y día.
3. Ordena cada grupo por hora de inicio y hora de término.
4. Compara los intervalos de tiempo.
5. Registra un choque cuando dos clases coinciden en el mismo aula y presentan traslape horario.

Esta validación no modifica la base de datos ni reasigna aulas. Su finalidad es informar a los usuarios sobre posibles conflictos.

### 18.6 Archivo Excel de entrada

El libro utilizado por la importación debe contener dos hojas:

- **Grupos:** nombre del grupo, semestre, especialidad, turno y aula fija.
- **Horarios:** semestre, grupo, especialidad, turno, aula, día, hora de inicio, hora de fin y materia.

Se recomienda revisar que:

- Las horas tengan formato de hora válido.
- Los nombres de los días estén escritos correctamente.
- Los nombres de grupos y aulas coincidan entre ambas hojas.
- Las aulas especiales tengan una clasificación autorizada.
- El archivo haya sido revisado antes de sustituir los datos existentes.

### 18.7 Pruebas y ejecución

Para comprobar el funcionamiento del proyecto, ejecutar:

```powershell
python manage.py test
```

Las pruebas actuales verifican que la vista principal muestre choques solamente en días laborables y que no genere resultados durante el fin de semana.

Antes de entregar una actualización, se debe comprobar:

- La carga de la página principal.
- Los filtros por grupo, aula, materia y día.
- La consulta de ocupación.
- El acceso al detalle de grupo.
- La descarga del archivo Excel.
- El acceso administrativo con una cuenta autorizada.
- La correcta identificación de choques en un día laborable.
- La ausencia de errores en consola y terminal.

### 18.8 Seguridad y mantenimiento

- Cambiar el valor de `DJANGO_SECRET_KEY` en producción y mantenerlo fuera del código fuente.
- Configurar `DJANGO_DEBUG=False` cuando la aplicación se publique.
- Registrar únicamente los dominios autorizados en `DJANGO_ALLOWED_HOSTS`.
- No compartir cuentas administradoras ni contraseñas.
- Realizar respaldos periódicos de la base de datos y del Excel fuente.
- Mantener actualizadas las versiones de Django y sus dependencias.
- Revisar los datos oficiales antes de mostrar cifras como resultados definitivos.
- En un entorno real, usar HTTPS y una base de datos administrada.

### 18.9 Descripción de rutas

| Ruta | Uso técnico |
|---|---|
| `/` | Ejecuta la vista `inicio` y los filtros principales. |
| `/grupo/<id>/` | Ejecuta `detalle_grupo` y muestra el horario del grupo seleccionado. |
| `/ocupacion/` | Ejecuta `ocupacion` y presenta las aulas según el día y el turno. |
| `/exportar-excel/` | Ejecuta `exportar_excel` y genera un libro de Excel. |
| `/admin/` | Muestra el sitio administrativo de Django. |

### 18.10 Solución de problemas técnicos

| Problema | Acción recomendada |
|---|---|
| La página no inicia | Confirmar que el entorno virtual está activo y que Django está instalado. |
| No se muestran los datos | Revisar si la base contiene registros y ejecutar la importación autorizada. |
| Error al importar el Excel | Verificar el nombre de las hojas, las columnas y el formato de las horas. |
| Los grupos no se visualizan | Comprobar que existan en la hoja **Grupos** y que tengan bloques asociados. |
| Un choque no aparece | Confirmar que ambos bloques tengan la misma aula y día, y que sus intervalos se traslapan. |
| Error de permisos | Utilizar una cuenta administrativa autorizada y comprobar la configuración de Django. |

## 19. Manual de usuario

### 19.1 Propósito del manual

Este manual explica cómo consultar horarios, revisar la ocupación de aulas y descargar información mediante la aplicación web. Está dirigido a alumnos, docentes, prefectura y personal administrativo autorizado.

### 19.2 Requisitos para usar la aplicación

Se necesita:

- Un equipo con conexión a Internet o a la red local del plantel.
- Un navegador actualizado, como Chrome, Edge o Firefox.
- La dirección proporcionada por el encargado del sistema.
- Permisos administrativos únicamente para entrar al panel `/admin/`.

### 19.3 Página principal

Al abrir la aplicación, se presenta un resumen con:

- La cantidad de grupos registrados.
- La cantidad de aulas y espacios registrados.
- Los posibles cruces detectados para el día actual.
- Una tabla con los bloques de horario.
- Las opciones de búsqueda y filtrado.

La información puede tardar en aparecer mientras se cargan los datos. Si el sitio no responde, el usuario deberá cerrar y volver a abrir el navegador o comunicar el problema al responsable técnico.

### 19.4 Buscar un horario

1. Escribir el nombre de un grupo, aula o materia en el campo de búsqueda.
2. Seleccionar un grupo del menú desplegable, si se desea un resultado específico.
3. Seleccionar un aula o un día.
4. Revisar los resultados que aparecen en la tabla.
5. Usar los botones de paginación para consultar más resultados.

Para volver a ver todos los registros, borrar los filtros y volver a cargar la página.

### 19.5 Consultar el horario de un grupo

1. Localizar el grupo en la lista principal o en el filtro correspondiente.
2. Seleccionar el nombre del grupo.
3. Revisar los días, horarios, materias y aulas asignadas.
4. Cambiar entre la vista de lista y la vista de tabla, cuando estén disponibles ambas opciones.

Esta vista permite confirmar cuándo debe asistir un grupo y dónde tiene asignada la clase.

### 19.6 Revisar posibles choques

El panel **Posibles cruces** muestra los conflictos registrados para el día actual.

Cada resultado indica:

- El día de la semana.
- La hora de inicio y término.
- El aula compartida.
- Los grupos implicados.
- Las materias correspondientes.

Si aparece un choque, se debe verificar la información con el horario oficial y la persona responsable antes de realizar cambios.

La aplicación solo informa posibles conflictos. Actualmente no mueve automáticamente grupos ni cambia aulas.

### 19.7 Consultar ocupación de aulas

1. Seleccionar la opción **Ocupación** en la barra superior.
2. Elegir el día que se desea revisar.
3. Seleccionar el turno, si la vista lo permite.
4. Consultar qué aulas están ocupadas o libres en las diferentes horas.
5. Verificar los espacios especiales antes de utilizarlos, porque pueden requerir autorización.

Los resultados pueden ayudar a localizar un aula alternativa, pero la dirección o prefectura debe aprobar el cambio.

### 19.8 Descargar el horario

1. Acceder a la página principal.
2. Seleccionar la opción **Descargar Excel**.
3. Esperar a que el navegador genere y descargue el archivo.
4. Abrir el archivo con Excel o una aplicación compatible.
5. Usar los filtros de la hoja para buscar grupos, aulas o materias.

No se deben compartir archivos que contengan información institucional si no existe autorización.

### 19.9 Panel administrativo

El panel administrativo está destinado al personal autorizado. Desde él pueden:

- Registrar o modificar aulas.
- Registrar o modificar grupos.
- Registrar, actualizar o eliminar bloques de horario.
- Revisar los datos almacenados.

Las modificaciones deben hacerse con prudencia. Antes de eliminar un registro, se debe confirmar que no existen horarios asociados o que se cuenta con una copia de respaldo.

### 19.10 Buenas prácticas de uso

- Consultar siempre el horario oficial antes de tomar una decisión.
- No compartir contraseñas ni cuentas administrativas.
- Reportar aulas inexistentes, nombres incorrectos o horarios contradictorios.
- Solicitar autorización antes de cambiar un grupo de aula.
- Actualizar los datos únicamente cuando exista información verificada.
- Evitar modificar registros masivamente desde el panel administrativo sin respaldo.
- Informar de manera clara los datos necesarios al reportar un problema: página, día, grupo, aula y hora.

### 19.11 Preguntas frecuentes

**¿La aplicación confirma que un aula está disponible?**

No necesariamente. La aplicación presenta los datos registrados y detecta traslapes. La disponibilidad real debe confirmarse con el plantel.

**¿Puede cambiar el aula de un grupo?**

Los usuarios comunes no deben realizar cambios. Una reasignación requiere autorización y debe registrarse mediante el panel administrativo por una persona responsable.

**¿Qué sucede si la aplicación no muestra choques?**

Significa que no encontró traslapes con los datos cargados para el día actual. No garantiza que no existan errores en el archivo fuente o que todos los espacios estén registrados.

**¿Por qué no aparecen choques el sábado o domingo?**

La aplicación considera únicamente los días de lunes a viernes y no registra bloques para el fin de semana.

**¿Qué hago si encuentro un dato incorrecto?**

Anotar el grupo, aula, día y horario afectados y reportarlos al responsable administrativo. No borrar ni sustituir información sin verificarla.

## 20. Evidencia de documentación

Como evidencia del trabajo realizado con TIC y buenas prácticas de redacción, el equipo podrá anexar:

- Capturas numeradas de la página principal, los filtros y los cruces detectados.
- Captura del panel administrativo y de las entidades de aula, grupo y bloque.
- Captura de la vista de ocupación por día.
- Captura de la descarga del archivo Excel.
- Copia del manual técnico y del manual de usuario.
- Resultado de las pruebas ejecutadas con `python manage.py test`.
- Registro de la fecha de actualización de los datos y responsable de la revisión.

Las imágenes deberán incluir pie de figura, fecha y una breve explicación de la función mostrada. En textos académicos se recomienda usar lenguaje claro, tiempos verbales consistentes, nombres completos de las pantallas y explicación de las acciones realizadas sin repetir información innecesaria.
