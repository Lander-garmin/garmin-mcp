# Reglas de entrenamiento de Lander (fuente única)

Este archivo es la ÚNICA fuente de reglas. Lo devuelve la herramienta `get_training_rules`
del conector Sync EU. Las correcciones de Lander prevalecen sobre cualquier dato histórico,
plantilla existente o entreno anterior de Garmin: nunca copies una plantilla vieja.

## Atleta
- Lander, 23 años, 70 kg, 173 cm. Lleva 10 años corriendo. Maratón de Valencia 06/12/2026 en
  3:27:34. Media maratón 1:39:42. Pulso en reposo base 42-46.
- Reloj: Forerunner 55. La fuerza se hace con la app "Pesas" del reloj, que carga el entreno de
  fuerza programado para hoy en el calendario de Garmin.

## Objetivos (desde el 14/12/2026)
1. Hyrox serio en 2027, aspirando a categoría Pro.
2. Hipertrofia: ganar músculo de tren superior y marcar, perdiendo grasa con mucho cardio.
3. Seguir mejorando en carrera para bajar de 3 horas en el próximo maratón (ritmo 4:15/km).

## Calendario semanal tipo (se aplica completo desde el 28/12/2026)
La letra de la semana la calcula `get_training_rules` (19-25/10/2026 = B; después alternan).
Ahora la letra solo decide la sesión de calidad del viernes.

| Día | Hora | Sesión | Nombre en calendario |
|---|---|---|---|
| L | — | Descanso total. Nunca se programa nada. | — |
| M | 17:30 | Pesas Hyrox Piernas + finisher | Plan M dd/mm Pesas Hyrox Piernas 70 min |
| X | 18:30 | Rodaje Z2 | Plan X dd/mm Rodaje Z2 N km |
| J | 17:30 | Pesas Push + finisher | Plan J dd/mm Pesas Push 70 min |
| V | 18:30 | Calidad: semana A series · semana B umbral | Plan V dd/mm Series 5x1000 / Plan V dd/mm Umbral 3x2 km |
| S | 11:00 | Pesas Pull + finisher | Plan S dd/mm Pesas Pull 70 min |
| D | 10:00 | Tirada larga por pulso | Plan D dd/mm Tirada larga N km |

Principios del reparto:
- Los días duros de pierna son M (fuerza), V (calidad) y D (tirada). J y S son tren superior.
- Nunca pierna pesada la víspera de las series ni de la tirada.
- Cada sesión de gimnasio dura unos 70 min: unos 50 min de fuerza y 15-20 min de finisher de cardio
  Hyrox.
- Nombres en el calendario: "Plan <letra día> <dd/mm> <descripción>". Las sesiones de fuerza llevan
  SIEMPRE la palabra "Pesas". `get_training_rules` devuelve los nombres de cada semana; la N de los
  kilómetros es la de partida y la revisión del domingo puede cambiarla.

## Vuelta tras el maratón (excepciones con fecha)
- Semana 14-20/12: SIN CARRERA (recuperación de piernas). Las sesiones de carrera se sustituyen por
  cardio de máquinas:
  - X 16/12: "Plan X 16/12 Pesas Motor Z2 50 min": 10' de remo suave + 3 rondas de 1000 m de remo +
    1000 m de SkiErg a 130-145 ppm + 3 paseos de granjero de 100 m con 2x24 kg.
  - V 18/12: "Plan V 18/12 Pesas Hyrox sin carrera 55 min": 10' de bici suave + 3 rondas (2' de
    descanso entre rondas) de 1000 m de SkiErg + trineo 60 s con 110 kg + 1000 m de remo +
    20 zancadas con mancuernas de 10 kg + 30 wall balls de 6 kg.
  - D 20/12: "Plan D 20/12 Pesas Motor Z2 60 min": 10' de bici suave + 3 rondas de 1500 m de remo +
    1000 m de SkiErg + 5' de bici a 130-145 ppm.
  - M, J y S: las pesas de la semana tipo (Hyrox Piernas, Push y Pull con sus finishers), sin subir
    ninguna carga. En el finisher del martes, los 3x1 km de cinta se cambian por 3x1000 m de remo.
- Semana 21-27/12 (vuelta a correr): X rodaje Z2 de 8 km · V rodaje suave de 8 km + 6 rectas de
  80 m (sin series) · D tirada de 12 km. La fuerza ya progresa con normalidad.
- Desde el 28/12 se aplica la semana tipo completa.

## Reglas de fuerza (hipertrofia)
- Máximo 6 bloques, contando el finisher como bloque.
- 1 serie de calentamiento en el primer bloque + 3 series de trabajo en todos los bloques de fuerza.
  Descanso de 180 s.
- Intensidad de hipertrofia: la última serie de cada ejercicio, a 1-2 repeticiones del fallo. Se
  indica en la `note`.
- Finisher: un bloque con `sets` = número de rondas, distancias en `meters`, tiempos en `seconds`,
  y descanso entre rondas de 90 s.
- exercise_name y category en inglés (enum de Garmin). La nota empieza por el nombre en castellano
  y sigue con el objetivo de progresión.
- Pesos en kg.
- Las correcciones de Lander prevalecen sobre cualquier dato histórico o plantilla existente.

### Ejercicios obligatorios
- Todo entreno cuyo nombre contenga "Push" lleva SIEMPRE Press banca (category BENCH_PRESS,
  exercise_name BARBELL_BENCH_PRESS, 77,5 kg x8, bloque propio).
- Todo entreno cuyo nombre contenga "Pull" lleva SIEMPRE Jalón con brazos rectos (category PULL_UP,
  exercise_name STRAIGHT_ARM_PULLDOWN, 34 kg x12).
- Solo se quitan si Lander lo pide expresamente en esa conversación. Nunca por ajustar volumen,
  tiempo o número de bloques. `preview_strength_workout` avisa en "warnings" si faltan, y con
  warnings no se crea el entreno.

### HYROX PIERNAS (martes)
1. Sentadilla (BARBELL_BACK_SQUAT) 80 kg x8. Peso FIJO.
2. SUPERSERIE: Zancadas con mancuernas 17 kg x12 + Wall balls 6 kg x20.
3. Hiperextensión con disco de 20 kg x20.
4. Paseo de granjero (CARRY / FARMERS_WALK) 2x24 kg x 100 m.
5. Sled Push 3x60 s con 110 kg totales. Progresión: +10 kg si completa los 60 s sin parar.
6. FINISHER (3 rondas, 90 s de descanso): 1 km de cinta a 4:30-4:45 + 500 m de SkiErg. Semana
   14-20/12: 1000 m de remo en lugar de la cinta.

### PUSH (jueves)
1. SUPERSERIE (con calentamiento): Press de hombro sentado con mancuernas 44 kg x12 + Elevación
   frontal con disco 10 kg x12.
2. Press banca 77,5 kg x8. El pecho no se prioriza.
3. Doble serie de tríceps en un bloque: Tríceps polea 22,5 kg x12 -> directo 15 kg x10.
4. SUPERSERIE: Elevaciones laterales 16,5 kg x20 + Face pull 37,5 kg x12.
5. FINISHER (5 rondas, sin descanso extra): 2 min de bici estática (INDOOR_BIKE / STATIONARY_BIKE)
   a 160-170 ppm + 1 min suave. El minuto suave es la recuperación: `rest_seconds` al mínimo
   del conector (5 s).

### PULL (sábado)
1. Dominada (CHIN_UP) con 5 kg de lastre x10 (con lastre: PULL_UP / WEIGHTED_CHIN_UP).
   Calentamiento sin lastre x8. Cuando haga 3x12 con lastre: +2,5 kg.
2. Remo con barra 85 kg x12.
3. Jalón con brazos rectos 34 kg x12.
4. Curl martillo 33 kg x12.
5. SUPERSERIE: Pies a barra x15 + Abdominal corto x12.
6. FINISHER (3 rondas, 90 s de descanso): 500 m de SkiErg + 500 m de remo ergómetro, RPE 7 (al
   día siguiente hay tirada).

### Progresión de fuerza (doble progresión)
- Todas las series de trabajo con las repeticiones objetivo -> +2,5 kg la semana siguiente.
- Falla repeticiones -> mantiene. Falla dos semanas seguidas -> baja un 10 %.
- Excepciones: la sentadilla se queda en 80 kg; el trineo sube solo según su regla; en la semana
  14-20/12 no se sube nada.
- Estaciones Hyrox (trineo, wall balls, zancadas, granjero): progresan hacia los pesos de la
  categoría Open y después hacia los de Pro (tabla siguiente).

### Pesos oficiales Hyrox (hombres)
Fuente: HYROX Rulebook Single, Season 26/27 (tabla de la página 8 y apartados 8.6, 8.7 y 8.8),
https://maintain.hyrox.com/rulebooks/HYROX_RulebookSingles_EN.pdf (consultado el 09/12/2026).

| Estación | Open hombres | Pro hombres |
|---|---|---|
| Sled Push (4 x 12,5 m) | 152 kg con trineo | 202 kg con trineo |
| Sled Pull (4 x 12,5 m) | 103 kg con trineo | 153 kg con trineo |
| Farmers Carry (200 m) | 2 x 24 kg | 2 x 32 kg |
| Sandbag Lunges (100 m) | saco de 20 kg | saco de 30 kg |
| Wall Balls (100 reps, diana a 3,00 m) | 6 kg | 9 kg |

## Carrera (objetivo: maratón sub-3, ritmo 4:15/km)
- Rodaje Z2 (miércoles): por distancia, pulso medio <=145, sin objetivo de ritmo. Desde el 28/12:
  10 km + 6 rectas de 80 m, subiendo 1 km por semana hasta 14 km.
- Calidad (viernes, desde el 01/01/2027):
  - Semana A, series: 20' de calentamiento + 5x1000 a 4:05-4:15 con 2' de recuperación + 10' de
    vuelta a la calma.
  - Semana B, umbral: 20' de calentamiento + 3x2 km a 4:15-4:20 con 2' de recuperación + 10' de
    vuelta a la calma.
  - Progresan con la regla de las series: ritmo en objetivo, pulso de recuperación por debajo de
    150 y RPE <=8.
- Tirada larga (domingo): por distancia, pulso medio 145-155, nunca por encima de 159.
  - Progresión por defecto de +2 km por semana: 27/12 12 km, 03/01 14 km, 10/01 16 km, 17/01 18 km,
    24/01 19 km y 31/01/2027 medio maratón (21,1 km).
  - Después, +1-2 km por semana según la revisión (si cumple pulso y RPE <=6), con tope de 21 km.
  - Se mantiene el medio maratón (21,1 km) el último domingo de cada mes, salvo diciembre: el
    primero es el 31/01/2027.
- Volumen semanal de carrera: como máximo +10 % por semana desde el 28/12.

### Bloque específico de maratón
PENDIENTE: fecha de maratón. Se definirá entonces (tiradas de 26-32 km con kilómetros a ritmo de
maratón).

## Cómo se escribe cada entreno en el conector (obligatorio)
Fuerza: `preview_strength_workout` -> revisar -> `create_strength_workout` con el token ->
`schedule_workout`. En cada ejercicio:
- `name` en inglés, `exercise_name` + `category` explícitos (tabla abajo), `display_name` en
  castellano (máx. 22 caracteres, es lo que se ve en el reloj) y `note` con el objetivo.
- Pesos con `weight` en kg (`weight_unit` "kg"; es el valor por defecto). Nunca libras.
- Calentamiento: en el PRIMER bloque, campo `warmup: {reps, weight}` (peso ligero). No uses
  `include_warmup`.
- `rest_seconds: 180` en todos los bloques de fuerza (Hyrox: 120 entre rondas).
- Superserie = varios ejercicios en el MISMO bloque (el descanso va solo al final del bloque).
  La doble serie de tríceps es un bloque con dos ejercicios Triceps Pressdown (22,5 x12 y 15 x10).
- Sled Push: `seconds: 60` + `weight` (serie por tiempo con peso; el reloj cuenta atrás y la
  cierra solo). Nunca reps.
- Hyrox: un bloque de `sets: 3` con los 6 pasos y `rest_seconds: 120`, más un bloque previo de
  calentamiento de 10' (Treadmill `seconds: 600`). Distancias con `meters`.
- El preview no debe mostrar avisos (warnings). Si los hay, corrige antes de crear.

| Ejercicio | category | exercise_name | display_name |
|---|---|---|---|
| Dominada | PULL_UP | CHIN_UP | Dominada |
| Remo con barra | ROW | BENT_OVER_ROW_WITH_BARBELL | Remo con barra |
| Jalón brazos rectos | PULL_UP | STRAIGHT_ARM_PULLDOWN | Jalon brazos rectos |
| Hiperextensión | HYPEREXTENSION | HYPEREXTENSION | Hiperextension |
| Curl martillo | CURL | DUMBBELL_HAMMER_CURL | Curl martillo |
| Pies a barra | CRUNCH | TOES_TO_BAR | Pies a barra |
| Abdominal corto | CRUNCH | CRUNCH | Abdominal corto |
| Press banca | BENCH_PRESS | BARBELL_BENCH_PRESS | Press banca |
| Press hombro mancuernas | SHOULDER_PRESS | SEATED_DUMBBELL_SHOULDER_PRESS | Press hombro manc. |
| Elevación frontal disco | SHOULDER_PRESS | WEIGHT_PLATE_FRONT_RAISE | Elev. frontal disco |
| Cruce de poleas | FLYE | CABLE_CROSSOVER | Cruce de poleas |
| Tríceps polea | TRICEPS_EXTENSION | TRICEPS_PRESSDOWN | Triceps polea |
| Elevaciones laterales | LATERAL_RAISE | DUMBBELL_LATERAL_RAISE | Elev. laterales |
| Face pull | ROW | FACE_PULL | Face pull |
| Sentadilla | SQUAT | BARBELL_BACK_SQUAT | Sentadilla |
| Zancadas mancuernas | LUNGE | WALKING_DUMBBELL_LUNGE | Zancadas manc. |
| Gemelo sentado | CALF_RAISE | SEATED_CALF_RAISE | Gemelo sentado |
| Abducción de cadera | HIP_STABILITY | STANDING_HIP_ABDUCTION | Abduccion cadera |
| Empuje de trineo | SLED | PUSH | Empuje trineo |
| Cinta | RUN_INDOOR | TREADMILL | Cinta |
| SkiErg | CHOP | CHOP | SkiErg |
| Remo ergómetro | ROW | INDOOR_ROW | Remo ergometro |
| Wall balls | SQUAT | WALL_BALL | Wall balls |
| Dominada con lastre | PULL_UP | WEIGHTED_CHIN_UP | Dominada lastre |
| Paseo de granjero | CARRY | FARMERS_WALK | Paseo granjero |
| Bici estática | INDOOR_BIKE | STATIONARY_BIKE | Bici estatica |

Carrera: `preview_running_workout` / `create_running_workout`:
- Rodaje Z2 (y rodaje suave de la semana 21-27/12): paso por distancia (`distance_meters`),
  `hr_min_bpm: 119`, `hr_max_bpm: 145`, sin ritmo; después, repeat de 6 x (80 m de recta sin
  objetivo + recuperación andando).
- Tirada larga: paso por distancia (`distance_meters`), `hr_min_bpm: 145`, `hr_max_bpm: 155`, sin
  ritmo. La nota indica "máximo 159".
- Series (semana A): 20' de calentamiento + repeat 5 x (1000 m a 4:05-4:15 + 2' de recuperación) +
  10' de vuelta a la calma, por ritmo.
- Umbral (semana B): 20' de calentamiento + repeat 3 x (2000 m a 4:15-4:20 + 2' de recuperación) +
  10' de vuelta a la calma, por ritmo.

## Revisión semanal de entrenador (cada domingo, antes de crear la semana siguiente)
QUÉ REVISAR:
- Carrera: ritmo por km, pulso medio y máximo, deriva de pulso, tiempo en zonas, pulso en las
  recuperaciones de las series, y la sensación (`feel`) y el RPE (`rpe`) que Lander puso en el reloj.
- Fuerza: reps y kg hechos frente a los planificados (`get_strength_sets`), y series completadas
  o fallidas: kg x repeticiones de la última serie de cada ejercicio frente al objetivo. La
  sensación y el RPE de la app Pesas también están en la actividad.
- Finisher y sesiones de máquinas: tiempo total y pulso medio.
- Recuperación: pulso en reposo frente a su base de 42-46, sueño y Body Battery.
- Peso corporal semanal si está en `get_weigh_ins`, para seguir la pérdida de grasa.

REGLAS DE DECISIÓN (sube / mantiene / baja):
- Fuerza: la doble progresión de arriba.
- Rodaje Z2: pulso medio <=145 -> +1 km la semana siguiente, hasta 14 km. Si pasa de 145 -> misma
  distancia y aviso.
- Calidad (series y umbral):
  - Ritmo en objetivo, pulso de recuperación por debajo de 150 y RPE <= 8 -> progresa.
  - Si no se cumple -> repite la misma sesión.
- Tirada larga:
  - Hasta el 31/01/2027 sigue la progresión por defecto (+2 km por semana) si cumple pulso y RPE.
  - Después: pulso medio <= 155, máximo <= 159 y RPE <= 6 -> +1-2 km, hasta 21 km.
  - Si no se cumple -> se repite.
- Volumen de carrera: como máximo +10 % por semana desde el 28/12.
- Pulso en reposo 3 o más ppm por encima de la base durante 2 días, o RPE alto en sesiones
  suaves -> semana de mantenimiento o descarga, sin subir nada.
- Si falta la valoración del reloj en una sesión, decide solo con datos objetivos y señálalo.

SALIDA EN EL INFORME SEMANAL:
- Una tabla: sesión -> decisión (sube / mantiene / baja) -> motivo en una línea con el dato que
  la justifica.
- Esas decisiones se aplican en los entrenos que se crean para la semana siguiente.

## Restricciones
- Solo la tarea del domingo crea entrenos. Las diarias solo leen.
- Un cambio entre semana se hace sustituyendo la plantilla (borrar la vieja y crear la nueva),
  nunca añadiendo otra.
- Todas las escrituras en Garmin pasan por preview + confirmation_token.
