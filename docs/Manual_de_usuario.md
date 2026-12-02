# En español
# Manual de usuario de PQRTrack

**Proyecto integrador — Algoritmia y Programación 2026-2**  
Universidad de Antioquia, Facultad de Ingeniería  
Ingeniería Industrial

## Contenido

1. [Introducción](#1-introducción)
2. [Cómo ejecutar el programa](#2-cómo-ejecutar-el-programa)
3. [Menú principal](#3-menú-principal)
4. [Registrar una PQRS](#4-registrar-una-pqrs)
5. [Consultar una PQRS](#5-consultar-una-pqrs)
6. [Registrar un cambio de estado](#6-registrar-un-cambio-de-estado)
7. [Estadísticas](#7-estadísticas)
8. [Comprobantes y archivos](#8-comprobantes-y-archivos)
9. [Ejemplo de uso del programa](#9-ejemplo-de-uso-del-programa)
10. [Salida del programa y solución de problemas](#10-salida-del-programa-y-solución-de-problemas)

## 1. Introducción

La gestión de las peticiones, quejas, reclamos y sugerencias (PQRS) que llegan a MEPEGA, además de comprender el registro de las mismas, supone llevar un seguimiento de lo que sucede con cada una de ellas desde que son recibidas hasta que son solucionadas. Si tenemos en cuenta que estas solicitudes pueden llegar desde distintas fuentes (de manera presencial, por correo electrónico o incluso por redes sociales), se entiende por qué llevar a cabo toda esta gestión mediante papel y lápiz puede llegar a dificultar tanto la búsqueda de una solicitud como el control de sus tiempos de respuesta.

Con PQRTrack buscamos facilitar estas actividades. El programa permite al administrador registrar las solicitudes relativas a los perros y gatos de la Universidad de Antioquia, asignarles su respectivo número de radicado y conocer el estado en que se encuentran. Asimismo, a partir de la información que se va registrando, es posible conocer algunas estadísticas que pueden ser útiles a la hora de decidir cuáles solicitudes requieren una mayor atención. El presente manual tiene como objetivo explicar cómo hacer uso de cada una de estas funcionalidades sin que sea necesario conocer el código que las sustenta.

## 2. Cómo ejecutar el programa

El programa puede ejecutarse desde una terminal que cuente con Python 3. En nuestro caso utilizaremos Visual Studio Code, desde donde podemos abrir el proyecto y acceder tanto al programa como a los documentos que este va generando.

En primer lugar, se debe descargar el proyecto desde el [repositorio de PQRTrack](https://github.com/AgentBaron456/MEGAPE-PROYECT) y abrir en Visual Studio Code la carpeta completa del mismo, no solamente la carpeta `src`. De esta forma tendremos acceso a los archivos de código y a aquellos otros archivos en los cuales se almacenará la información.

Una vez abierta la carpeta, abrimos una terminal (*Terminal > New Terminal*). Para comprobar que Python se encuentra instalado podemos escribir:

```bash
python --version
```

La única librería externa que requiere nuestro programa es `pytz`, con la cual obtenemos la fecha y hora de Colombia. Para instalarla, nos dirigimos a la misma terminal y ejecutamos:

```bash
python -m pip install -r requirements.txt
```

Posteriormente, ya podemos iniciar el programa:

```bash
python src/main.py
```

En algunos equipos, especialmente aquellos que utilizan Linux —como puede suceder en un Chromebook con su entorno Linux—, el comando para llamar a Python es `python3`. En tal caso, utilizaremos `python3` en lugar de `python` en los comandos anteriores. Si el sistema no permite instalar la librería en el entorno global, podemos crear un entorno virtual desde la carpeta raíz (`python3 -m venv .venv`), activarlo (`source .venv/bin/activate`) e instalar la dependencia allí. Lo importante es que la librería sea instalada en el mismo entorno de Python donde vamos a ejecutar el programa.

## 3. Menú principal

Al ejecutar el programa nos encontraremos con el siguiente menú en la consola:

```text
GESTOR DE PQRS
1. Registrar PQRS
2. Consultar PQRS
3. Registrar cambio en PQRS
4. Estadísticas
5. Salir
Seleccione una opción:
```

Para acceder a cualquiera de las funcionalidades, basta con escribir el número que aparece al lado de la opción y presionar Enter. No necesitamos escribir el nombre completo de la opción; si queremos consultar una solicitud, por ejemplo, basta con ingresar el número `2`. Si llegamos a ingresar un valor que no corresponde a ninguna de las opciones disponibles, se nos pedirá elegir nuevamente.

## 4. Registrar una PQRS

Esta es la primera de las actividades que podemos llevar a cabo en PQRTrack. Seleccionando la opción `1` del menú principal, nos encontraremos en primer lugar con los cuatro tipos de solicitudes que podemos registrar: petición, queja, reclamo o sugerencia. Seleccionar correctamente el tipo de solicitud tiene su importancia, pues cada uno de ellos será almacenado en un documento diferente y tendrá su propia secuencia de números de radicado.

Una vez seleccionado el tipo de solicitud, el programa nos irá pidiendo los datos de la persona que realiza la PQRS, para posteriormente pedirnos aquellos datos que guardan relación directa con la solicitud.

### 4.1. Datos del solicitante

| Dato solicitado | Consideraciones al ingresarlo |
|---|---|
| Nombre completo | Debe tener de 3 a 100 caracteres. Se permiten letras (incluyendo las tildes y la ñ), espacios, guiones y apóstrofes, mas no números. |
| Tipo de documento | Escribir `CC`, `TI`, `CE`, `PP` o `NIT`, según corresponda a cédula de ciudadanía, tarjeta de identidad, cédula de extranjería, pasaporte o número de identificación tributaria. |
| Número de documento | Debe estar compuesto exclusivamente por números, de 3 a 15 dígitos. |
| Tipo de teléfono | Escribir `Celular`, `Fijo`, `Corporativo` u `Otro`. |
| Teléfono | Ingresar sus 10 dígitos, sin espacios ni guiones. |
| Correo electrónico | Debe seguir una estructura válida (por ejemplo, `ana@example.com`) y no superar los 254 caracteres. |
| Dirección | Es el único dato opcional. Si se ingresa, debe tener de 5 a 200 caracteres y puede incluir letras, números, espacios, #, guiones, puntos y barras. |

La dirección, en caso de que no se disponga de ella, podemos dejarla vacía presionando Enter. Si nos equivocamos al ingresar cualquiera de los datos, el programa no continuará al siguiente campo hasta que hayamos ingresado uno que cumpla con las condiciones anteriormente descritas.

### 4.2. Datos de la solicitud

No debe confundirse la fecha de radicación que el administrador ingresa con la fecha de registro que el programa obtiene automáticamente al guardar la solicitud (una PQRS pudo haber llegado el día anterior y estar siendo ingresada apenas hoy). Para la primera se nos pedirá la fecha en formato `DD/MM/AAAA` y, seguidamente, la hora en formato `HH:MM` de 24 horas. Tanto la fecha como la hora deben ser existentes y no pueden corresponder a un momento futuro.

El sistema nos preguntará entonces por el canal por el que llegó la solicitud, para cuya elección dispone de las siguientes opciones:

| Número | Canal de recepción |
|---:|---|
| 1 | Presencial |
| 2 | Correo electrónico |
| 3 | Página web |
| 4 | Teléfono |
| 5 | Redes sociales |
| 6 | Otro |

Debemos ingresar también el asunto de la PQRS, que ha de tener de 5 a 150 caracteres (se admiten letras, números y signos de puntuación básicos), y una descripción más detallada de la misma, cuya extensión estará comprendida entre 20 y 2000 caracteres. El asunto es, por así decirlo, una forma de identificar de manera breve aquello sobre lo que trata la solicitud, mientras que en su descripción podremos especificar con mayor libertad lo que sucedió o lo que se solicita.

Finalmente, debemos indicar si la solicitud guarda relación con un perro (`1`) o con un gato (`2`), al igual que el campus al que corresponde:

| Número | Campus relacionado |
|---:|---|
| 1 | Campus Medellín - Ciudad Universitaria |
| 2 | Campus Medellín - Ciudadela Robledo |
| 3 | Campus en el Área de la salud |
| 4 | Campus Medellín - Sede de Posgrado |
| 5 | Campus Medellín - Edificio San Ignacio |
| 6 | Campus Medellín - Antigua Escuela de Derecho |
| 7 | Campus Medellín - Edificio Antioquia |
| 8 | Campus Medellín - Casas Patrimoniales |
| 9 | Campus Medellín - Edificio de Extensión |

### 4.3. ¿Qué sucede después de registrar la solicitud?

Al quedar registrada la PQRS, el programa le asigna un ID consecutivo y el estado **Registrada**. Asimismo, determina la fecha máxima de respuesta sumando 30 días calendario a la fecha de registro. Se genera un comprobante que podemos consultar en la consola y que queda guardado en un archivo TXT. Sabremos que el registro fue realizado correctamente cuando aparezca el mensaje `PQRS registrada correctamente.`

Es importante guardar tanto el ID como el tipo de solicitud (una petición con ID `000001` no es la misma solicitud que una queja con ese mismo ID).

## 5. Consultar una PQRS

Si seleccionamos la opción `2` del menú principal, el programa nos permite consultar las solicitudes de tres maneras diferentes:

| Número | Consulta |
|---:|---|
| 1 | Todas las PQRS, independientemente del estado en que se encuentren. |
| 2 | Únicamente las PQRS activas, es decir, aquellas que están registradas o en proceso. |
| 3 | Una PQRS en particular, mediante su tipo e ID. |

Las dos primeras alternativas son especialmente útiles cuando queremos ver de manera general los casos que estamos gestionando, pues podemos conocer su asunto, estado y fecha máxima de respuesta sin necesidad de acceder a ellos uno por uno. Después de mostrarnos la información, y siempre que existan registros, podremos decidir si queremos generar el comprobante de uno de ellos.

Si lo que queremos es conocer la información de una sola PQRS, elegimos la tercera alternativa. Seleccionamos su tipo e ingresamos su ID (podemos escribir `1` en lugar de `000001`). El sistema mostrará el comprobante con el estado actual de la solicitud y lo guardará en la carpeta `data`. Si no encuentra una solicitud con esas características, nos informará de ello y volveremos al menú principal.

## 6. Registrar un cambio de estado

En el transcurso de la gestión de una PQRS nos veremos en la necesidad de cambiar su estado. Una solicitud que acaba de ser registrada no ha recibido necesariamente una respuesta; cuando se empieza a gestionar pasa a encontrarse en proceso y, una vez solucionada, podemos dar por terminada su gestión.

```mermaid
flowchart LR
    A[Registrada] --> B[En proceso] --> C[Solucionada]
```

Para registrar cualquiera de estos cambios debemos dirigirnos a la opción `3` del menú principal, seleccionar el tipo de solicitud e ingresar el ID correspondiente. El programa nos mostrará su estado actual antes de pedirnos que seleccionemos uno nuevo:

- `1`: En proceso.
- `2`: Solucionada.

El orden anteriormente descrito debe respetarse. Por consiguiente, no podemos pasar una solicitud de Registrada a Solucionada de manera directa, ni podemos devolver al estado Registrada una que ya se encuentre en proceso. Si intentamos hacerlo, el programa rechazará el cambio. Cuando cambiamos una solicitud a Solucionada, se guarda también la fecha y hora en que esto sucede; a partir de esta información se calculará posteriormente el tiempo que tomó darle solución.

## 7. Estadísticas

Conforme va aumentando el número de solicitudes registradas, puede resultar difícil, incluso consultándolas una por una, hacerse una idea del comportamiento general de las mismas. Por esto, al seleccionar la opción `4` del menú principal, contamos con seis estadísticas que nos permiten contemplar desde distintos aspectos la gestión de nuestras PQRS.

| Estadística | ¿Qué podemos conocer a partir de ella? |
|---|---|
| Promedio de días de respuesta | Cuántos días calendario, en promedio, han transcurrido desde el registro hasta la solución de las PQRS solucionadas. El resultado se redondea al entero más cercano; si no hay solicitudes solucionadas con fecha de solución registrada, aparece `N/A`. |
| Cantidad por tipo de solicitud | Cuántas peticiones, quejas, reclamos y sugerencias se han registrado. |
| Cantidad por tipo de mascota | Cuántas de las solicitudes guardan relación con perros y cuántas con gatos. |
| Cantidad por estado | Cuántas solicitudes están registradas, en proceso o solucionadas, lo cual permite conocer qué parte de ellas está aún pendiente de ser atendida. |
| PQRS activas más antiguas | Cuáles solicitudes activas llevan más tiempo desde su fecha de radicación. Si varias tienen la misma fecha más antigua, se muestran todas ellas. |
| PQRS por vencer y vencidas | Cuáles solicitudes activas tienen de 0 a 5 días para llegar a su fecha máxima de respuesta y cuáles ya han sobrepasado dicha fecha, incluyendo sus días de atraso. |

Estas estadísticas no son necesariamente una respuesta definitiva acerca de qué solicitud debemos solucionar primero, pero sí nos ayudan a identificar aspectos sobre los que debemos poner una mayor atención. Por ejemplo, conocer cuáles PQRS están a punto de vencer puede ayudarnos a evitar que se sobrepase su plazo de respuesta. Los resultados se muestran en la consola y se vuelven a calcular cada vez que utilizamos esta opción.

## 8. Comprobantes y archivos

La información que ingresamos no desaparece cuando cerramos el programa. PQRTrack la almacena en cuatro archivos planos que encontraremos en la carpeta `data` del proyecto:

| Archivo | Información que contiene |
|---|---|
| `Peticion.txt` | Peticiones registradas. |
| `Queja.txt` | Quejas registradas. |
| `Reclamo.txt` | Reclamos registrados. |
| `Sugerencia.txt` | Sugerencias registradas. |

En esa misma carpeta encontraremos los comprobantes. Para la primera petición que se registre, por ejemplo, se generará `Radicado_Petición_000001.txt`; si posteriormente consultamos dicha petición, encontraremos `Consulta_Petición_000001.txt`. Los comprobantes contienen el número de radicado, los datos del solicitante, la fecha y hora de radicación y registro, el asunto, la clasificación de la PQRS, su estado y su fecha máxima de respuesta. La descripción detallada está almacenada en el documento de la solicitud, mas no se incluye en el comprobante. Si no se ingresó una dirección, aparecerá `N/A` en su lugar.

Podemos abrir los comprobantes directamente desde Visual Studio Code o desde cualquier editor de texto. Se recomienda utilizar una fuente monoespaciada para observar adecuadamente su marco de 120 caracteres por línea. Conviene distinguir el comprobante inicial del de consulta, pues el primero conserva la información correspondiente al momento del registro, mientras que el segundo se actualiza cada vez que volvemos a consultar esa misma PQRS.

## 9. Ejemplo de uso del programa

Supongamos que una persona desea conocer los servicios de consulta veterinaria disponibles para su perro en la Ciudadela Robledo y que su solicitud fue realizada de manera presencial. Para que podamos seguir el ejemplo sin utilizar datos personales reales, ingresaremos información ficticia. Partiremos de un programa cuyos archivos de datos se encuentran vacíos.

Seleccionamos `1` en el menú principal y vamos ingresando, en el orden en que nos lo pide la consola, la siguiente información:

| Campo | Lo que escribimos |
|---|---|
| Tipo de solicitud | `1` (Petición) |
| Nombre | Ana María Pérez |
| Tipo y número de documento | `CC`, posteriormente `1234567890` |
| Tipo y número de teléfono | `Celular`, posteriormente `3000000000` |
| Correo electrónico | `ana@example.com` |
| Dirección | Presionamos Enter sin escribir nada. |
| Fecha y hora de radicación | `30/11/2026`, posteriormente `09:30` (puede usarse otra fecha anterior al día de la prueba). |
| Canal de recepción | `1` (Presencial) |
| Asunto | Solicitud de consulta veterinaria |
| Descripción | Solicito información sobre la atención veterinaria para mi perro. |
| Tipo de mascota | `1` (Perro) |
| Campus relacionado | `2` (Ciudadela Robledo) |

Al terminar, el programa nos asignará el ID `000001` (si no hay peticiones registradas previamente) y generará su comprobante. Algunos de los datos que encontraremos en él serán los siguientes:

```text
ID: 000001
Fecha y hora de radicacion: 2026-11-30 09:30
Estado: Registrada
Nombre: Ana María Pérez
Direccion: N/A
Tipo de solicitud: Petición
Canal: Presencial
Mascota: Perro
Campus: Campus Medellín - Ciudadela Robledo
Asunto: Solicitud de consulta veterinaria
```

El fragmento anterior omite el marco y los demás datos del comprobante para facilitar su lectura en este manual. La fecha de registro y la fecha máxima de respuesta serán calculadas según el día en que se ejecute la prueba.

Sigamos ahora con la gestión de esa misma petición:

| Acción | Opciones que debemos ingresar, en orden |
|---|---|
| Consultarla | Menú principal `2`, consulta `3`, tipo `1`, ID `1`. |
| Pasarla a En proceso | Menú principal `3`, tipo `1`, ID `1`, nuevo estado `1`. |
| Verificar el cambio | Menú principal `2`, consulta `3`, tipo `1`, ID `1`. |
| Pasarla a Solucionada | Menú principal `3`, tipo `1`, ID `1`, nuevo estado `2`. |
| Consultar las estadísticas | Menú principal `4`. |

Si hasta el momento esta ha sido nuestra única PQRS y realizamos todos los cambios el mismo día, encontraremos una petición registrada en total, una solicitud relativa a un perro, una solicitud solucionada y un promedio de respuesta de cero días calendario (por haberla solucionado en la misma fecha en que se registró). Si volvemos a consultar su comprobante, veremos que su estado es ahora Solucionada, mientras que su comprobante inicial seguirá teniendo el estado Registrada. Con ello podemos observar cómo la información que se va generando durante cada una de las actividades se relaciona con la que utilizan las demás.

## 10. Salida del programa y solución de problemas

Cuando hayamos terminado de utilizar PQRTrack, ingresamos `5` en el menú principal. No es necesario guardar los cambios de manera adicional, pues aquellos registros y cambios de estado que ya hayan sido confirmados quedan almacenados en sus respectivos archivos. Si cerramos la terminal en medio del ingreso de una nueva PQRS, esta no quedará registrada hasta que hayamos terminado de ingresar todos sus datos y el programa confirme el registro.

Puede que durante el uso del programa nos encontremos con alguna de las siguientes situaciones:

| Situación | Qué podemos hacer |
|---|---|
| El computador no reconoce `python`. | Verificar que Python esté instalado e intentar con `python3`. |
| Aparece `No module named 'pytz'`. | Instalar las dependencias mediante `python -m pip install -r requirements.txt` utilizando el mismo intérprete con el que ejecutamos el programa. |
| No se encuentra `src/main.py` o algún archivo de la carpeta `data`. | Abrir la carpeta raíz completa del proyecto, verificando que tanto `src` como `data` permanezcan dentro de ella. |
| No se acepta un dato ingresado. | Atender al mensaje que nos indica cuál condición no se está cumpliendo y corregir el dato. |
| No se encuentra una solicitud que queremos consultar. | Comprobar su tipo y número de radicado; estos dos datos deben corresponder a la misma PQRS. |
| No se permite cambiar un estado. | Verificar que se está siguiendo el orden establecido: Registrada, En proceso, Solucionada. |

Por último, es aconsejable no modificar de manera manual los registros que encontramos en los documentos de la carpeta `data`, pues es precisamente de estos documentos de donde el programa obtiene la información para realizar las consultas y calcular sus estadísticas. Si queremos preservar los registros al cambiar de computador o actualizar el programa, debemos guardar una copia de esa carpeta con el programa cerrado. PQRTrack está concebido para que una persona administre los datos localmente; no incorpora mecanismos de autenticación ni coordinación de varios usuarios simultáneos. Por esta razón, los archivos con información personal deben mantenerse bajo el cuidado del administrador y no publicarse en el repositorio. Para llevar a cabo demostraciones del funcionamiento del programa se pueden utilizar datos ficticios, como los del ejemplo anterior.

---

# In English
# PQRTrack User Manual

**Integrated Project — Algorithms and Programming 2026-2**  
University of Antioquia, Faculty of Engineering  
Industrial Engineering

## Content

1. [Introduction](#1-introduction)
2. [How to run the program](#2-how-to-run-the-program)
3. [Main Menu](#3-main-menu)
4. [Register a PQRS](#4-register-a-pqrs)
5. [Consult a PQRS](#5-consult-a-pqrs)
6. [Register a status change](#6-register-a-status-change)
7. [Statistics](#7-statistics)
8. [Receipts and files](#8-receipts-and-files)
9. [Example of program usage](#9-example-of-program-usage)
10. [Program Exit and Troubleshooting](#10-program-exit-and-troubleshooting)

## 1. Introduction

Managing the requests, complaints, claims, and suggestions (PQRS) received by MEPEGA involves not only registering them but also tracking each one from receipt to resolution. Given that these requests can come from various sources (in person, by email, or even through social media), it's understandable why managing this entire process using only pen and paper can make it difficult to both locate a specific request and monitor response times.

With PQRTrack, we aim to simplify these tasks. The program allows administrators to register requests related to dogs and cats at the University of Antioquia, assign them a tracking number, and monitor their status. Furthermore, the recorded information provides statistics that can be useful in determining which requests require more attention. This manual explains how to use each of these features without requiring knowledge of the underlying code.

## 2. How to run the program

The program can be run from a terminal that has Python 3. In our case we will use Visual Studio Code, from where we can open the project and access both the program and the documents it generates.

First, you must download the project from the PQRTrack repository [https://github.com/AgentBaron456/MEGAPE-PROYECT] and open the entire project folder in Visual Studio Code, not just the `src` folder. This will give you access to the code files and the other files where the data will be stored.

Once the folder is open, open a terminal (*Terminal > New Terminal*). To check that Python is installed, you can type:

```bash
python --version
```

The only external library our program requires is `pytz`, which we use to obtain the date and time for Colombia. To install it, we go to the same terminal and run:

```bash
python -m pip install -r requirements.txt
```

After that, we can start the program:

```bash
python src/main.py
```

On some computers, especially those running Linux—such as a Chromebook with its Linux environment—the command to launch Python is `python3`. In such cases, we'll use `python3` instead of `python` in the commands above. If the system doesn't allow installing the library in the global environment, we can create a virtual environment from the root directory (`python3 -m venv .venv`), activate it (`source .venv/bin/activate`), and install the dependency there. The important thing is that the library is installed in the same Python environment where we'll run the program.

## 3. Main Menu

When you run the program, you will see the following menu in the console:

```text
PQRS MANAGER
1. Register complaints, claims, and requests (PQRS)
2. Check PQRS
3. Register change in PQRS
4. Statistics
5. Exit
Select an option:
```

To access any of the features, simply type the number next to the option and press Enter. You don't need to type the full option name; if you want to check a request, for example, just enter the number '2'. If you enter a value that doesn't correspond to any of the available options, you will be asked to choose again.

## 4. Register a PQRS

This is the first activity we can perform in PQRTrack. By selecting option '1' from the main menu, we will first encounter the four types of requests we can register: petition, complaint, claim, or suggestion. Selecting the correct type of request is important, as each will be stored in a different document and will have its own sequence of reference numbers.

Once the type of request has been selected, the program will ask for the details of the person making the PQRS, and subsequently ask for the data that is directly related to the request.

### 4.1. Applicant Details

| Requested data | Considerations when entering it |
|---|---|
| Full name | Must be 3 to 100 characters. Letters (including accented characters and ñ), spaces, hyphens, and apostrophes are allowed, but not numbers. |
| Document Type | Enter `CC`, `TI`, `CE`, `PP` or `NIT`, as appropriate for national identity card, identity card, foreign resident card, passport or tax identification number. |
| Document number | Must consist exclusively of numbers, from 3 to 15 digits. |
| Phone type | Enter `Mobile`, `Landline`, `Corporate`, or `Other`. |
| Telephone | Enter your 10 digits, without spaces or hyphens. |
| Email address | It must follow a valid structure (for example, `ana@example.com`) and not exceed 254 characters. |
| Address | This is the only optional field. If entered, it must be between 5 and 200 characters and can include letters, numbers, spaces, #, hyphens, periods, and slashes.

If the address is unavailable, we can leave it blank by pressing Enter. If we make a mistake entering any of the data, the program will not continue to the next field until we have entered data that meets the previously described conditions.

### 4.2. Application Details

The filing date entered by the administrator should not be confused with the registration date automatically obtained by the program when saving the request (a complaint, claim, or request may have arrived the previous day and is only being entered today). For the former, you will be asked for the date in `DD/MM/YYYY` format and then the time in `HH:MM` 24-hour format. Both the date and time must be current and cannot correspond to a future date.

The system will then ask us for the channel through which the request arrived, for which it has the following options:

| Number | Reception Channel |
|---:|---|
| 1 | In-person |
| 2 | Email |
| 3 | Website |
| 4 | Telephone |
| 5 | Social Networks |
| 6 | Other |

We must also enter the subject of the complaint, which must be between 5 and 150 characters long (letters, numbers, and basic punctuation marks are allowed), and a more detailed description of it, which must be between 20 and 2000 characters long. The subject is, so to speak, a way to briefly identify what the request is about, while in the description we can specify more freely what happened or what is being requested.

Finally, we must indicate whether the request relates to a dog (`1`) or a cat (`2`), as well as the campus it corresponds to:

| Number | Related Campus |
|---:|---|
| 1 | Medellín Campus - University City |
| 2 | Medellín Campus - Robledo Citadel |
| 3 | Campus in the Health Area |
| 4 | Medellín Campus - Postgraduate Studies Center |
| 5 | Medellín Campus - San Ignacio Building |
| 6 | Medellín Campus - Former Law School |
| 7 | Medellín Campus - Antioquia Building |
| 8 | Medellín Campus - Heritage Houses |
| 9 | Medellín Campus - Extension Building |

### 4.3. What happens after registering the application?

Once the complaint, claim, or request (PQRS) is registered, the program assigns it a sequential ID and the status **Registered**. It also determines the maximum response date by adding 30 calendar days to the registration date. A receipt is generated, which can be viewed in the console and is saved in a TXT file. We will know the registration was successful when the message `PQRS successfully registered` appears.

It is important to save both the ID and the type of request (a request with ID `000001` is not the same request as a complaint with that same ID).

## 5. Submit a PQRS (Petition, Complaint, Claim, or Suggestion)

If we select option `2` from the main menu, the program allows us to view the requests in three different ways:

| Number | Inquiry |
|---:|---|
| 1 | All complaints, claims, and requests (PQRS), regardless of their status. |
| 2 | Only active complaints, claims, and requests (PQRS), that is, those that are registered or in process. |
| 3 | A specific PQRS (Petition, Complaint, Claim, or Suggestion), using its type and ID. |

The first two options are especially useful when we want a general overview of the cases we're managing, as we can see their subject, status, and maximum response date without having to access them individually. After displaying the information, and provided records exist, we can decide whether to generate a receipt for one of them.

If we want to see the information for a single complaint, claim, or request (PQRS), we choose the third option. We select its type and enter its ID (we can type `1` instead of `000001`). The system will display the receipt with the current status of the request and save it in the `data` folder. If it doesn't find a request with those characteristics, it will inform us, and we will return to the main menu.

## 6. Register a change of status

During the processing of a complaint, claim, or request (PQRS), we may need to change its status. A newly registered request has not necessarily received a response; once processing begins, it enters the "in process" stage, and once resolved, its management can be considered complete.

mermaid
flowchart LR
    A[Registered] --> B[In process] --> C[Solved]
```

To register any of these changes, go to option `3` in the main menu, select the request type, and enter the corresponding ID. The program will show you its current status before asking you to select a new one.

- `1`: In process.
- `2`: Solved.

The order described above must be respected. Therefore, we cannot directly move a request from Registered to Resolved, nor can we return a request already in process to the Registered state. If we attempt to do so, the program will reject the change. When we change a request to Resolved, the date and time this occurs are also saved; this information will later be used to calculate the time it took to resolve the request.

## 7. Statistics

As the number of registered requests increases, it can become difficult, even by reviewing them one by one, to get a general idea of ​​their overall behavior. Therefore, by selecting option '4' from the main menu, we have access to six statistics that allow us to view the management of our complaints, claims, and requests (PQRS) from different perspectives.

| Statistics | What can we learn from it? |
|---|---|
| Average response time | How many calendar days, on average, have elapsed from registration to resolution of resolved complaints, claims, and requests (PQRS). The result is rounded to the nearest whole number; if there are no resolved requests with a recorded resolution date, `N/A` appears.
| Quantity by type of request | How many requests, complaints, claims, and suggestions have been registered. |
| Quantity by pet type | How many of the applications are related to dogs and how many to cats. |
| Quantity by status | How many requests are registered, in process, or resolved, allowing you to know what portion is still pending.
| Oldest active complaints, claims, and requests | Which active requests have been active the longest since their filing date. If several have the same oldest date, all of them are shown.
| Complaints, Claims, and Requests (PQRS) due and overdue | Which active requests have 0 to 5 days to reach their maximum response date and which have already exceeded that date, including any delays. |

These statistics aren't necessarily a definitive answer as to which request we should address first, but they do help us identify areas that require more attention. For example, knowing which complaints, claims, and requests (PQRS) are about to expire can help us avoid exceeding their response deadlines. The results are displayed in the console and are recalculated each time this option is used.

## 8. Receipts and files

The information we enter does not disappear when we close the program. PQRTrack stores it in four flat files that we will find in the project's `data` folder:

| File | Information it contains |
|---|---|
| `Petition.txt` | Registered requests. |
| `Complaint.txt` | Registered complaints. |
| `Reclamo.txt` | Registered claims. |
| `Suggestion.txt` | Suggestions recorded. |

In that same folder, you'll find the receipts. For the first request submitted, for example, a file named `Radicado_Petición_000001.txt` will be generated; if you later check that request, you'll find `Consulta_Petición_000001.txt`. The receipts contain the receipt number, the applicant's information, the date and time of submission and registration, the subject, the PQRS classification, its status, and the maximum response date. The detailed description is stored in the request document but is not included in the receipt. If an address was not entered, `N/A` will appear instead.

We can open the receipts directly from Visual Studio Code or any text editor. It's recommended to use a monospaced font to properly view the 120-character-per-line limit. It's important to distinguish between the initial receipt and the consultation receipt, as the former retains the information from the time of registration, while the latter is updated each time we revisit that same complaint, claim, or request (PQRS).

## 9. Example of program usage

Let's suppose a person wants to know the veterinary consultation services available for their dog in Ciudadela Robledo and that their request was made in person. To continue the example without using real personal data, we will enter fictitious information. We will start with a program whose data files are empty.

We select `1` in the main menu and enter the following information in the order requested by the console:

| Field | What we write |
|---|---|
| Type of request | `1` (Request) |
| Name | Ana María Pérez |
| Document type and number | `CC`, later `1234567890` |
| Phone type and number | `Cell`, then `3000000000` |
| Email | `ana@example.com` |
| Address | We press Enter without typing anything. |
| Filing date and time | `30/11/2026`, subsequently `09:30` (another date prior to the day of the test may be used). |
| Reception Channel | `1` (In-person) |
| Subject | Veterinary consultation request |
| Description | I am requesting information about veterinary care for my dog.
| Pet type | `1` (Dog) |
| Related Campus | `2` (Robledo Citadel) |

Upon completion, the program will assign us ID `000001` (if no requests have been previously registered) and generate a receipt. Some of the information included in it will be the following:

```text
ID: 000001
Date and time of filing: 2026-11-30 09:30
Status: Registered
Name: Ana María Pérez
Address: N/A
Type of request: Petition
Channel: In-person
Pet: Dog
Campus: Medellín Campus - Robledo Citadel
Subject: Veterinary consultation request
```

The preceding section omits the frame and other data from the receipt to facilitate its reading in this manual. The registration date and the maximum response date will be calculated based on the day the test is run.

Let's continue now with the handling of that same request:

| Action | Options we must enter, in order |
|---|---|
| Consult it | Main menu `2`, query `3`, type `1`, ID `1`. |
| Move it to In Process | Main Menu `3`, Type `1`, ID `1`, New Status `1`. |
| Verify the change | Main menu `2`, query `3`, type `1`, ID `1`. |
| Move to Solved | Main Menu `3`, Type `1`, ID `1`, New Status `2`. |
| View statistics | Main menu `4`. |

If this has been our only complaint, claim, or request (PQRS) so far, and we make all the changes on the same day, we will find one registered request in total, one request related to a dog, one resolved request, and an average response time of zero calendar days (because it was resolved on the same date it was registered). If we check its receipt again, we will see that its status is now Resolved, while its initial receipt will still have the status Registered. This allows us to observe how the information generated during each activity is related to the information used by the others.

## 10. Program Exit and Troubleshooting

Once we have finished using PQRTrack, we enter `5` in the main menu. It is not necessary to save the changes additionally, as any entries and status changes that have already been confirmed are stored in their respective files. If we close the terminal while entering a new PQRS, it will not be registered until we have finished entering all its data and the program confirms the registration.

During the use of the program, we may encounter one of the following situations:

| Situation | What we can do |
|---|---|
The computer does not recognize `python`. | Verify that Python is installed and try using `python3`.
| The message `No module named 'pytz'` appears. | Install the dependencies using `python -m pip install -r requirements.txt` with the same interpreter used to run the program.
| `src/main.py` or some file in the `data` folder could not be found. | Open the entire project root folder, verifying that both `src` and `data` remain within it.
| The entered data is not accepted. | Pay attention to the message indicating which condition is not being met and correct the data.
| The request you are looking for could not be found. | Check its type and file number; these two pieces of information must correspond to the same PQRS (Petition, Complaint, Claim, or Suggestion).
| Changing a status is not allowed. | Verify that the established order is being followed: Registered, In Process, Resolved. |

Finally, it is advisable not to manually modify the records found in the documents within the `data` folder, as this is precisely where the program obtains the information to perform queries and calculate its statistics. If you want to preserve the records when changing computers or updating the program, you should save a copy of this folder with the program closed. PQRTrack is designed for local data management by a single person; it does not incorporate authentication mechanisms or support for multiple simultaneous users. For this reason, files containing personal information must be kept under the administrator's care and not published in the repository. To demonstrate the program's functionality, you can use fictitious data, such as that in the previous example.
