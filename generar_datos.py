import random
import csv
import os

random.seed(2026)

OUT = "/sessions/hopeful-optimistic-fermi/mnt/outputs/jamovi-para-investigadores/Datos"
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------
# 1. estudiantes.csv — dataset principal (limpio) — n = 60
# ---------------------------------------------------------------

grupos = ["A", "B"]
generos = ["Femenino", "Masculino"]
motivaciones = ["Baja", "Media", "Alta"]
motiv_weight = [0.25, 0.45, 0.30]

rows = []
for i in range(1, 61):
    sid = f"E{i:03d}"
    grupo = random.choice(grupos)
    genero = random.choice(generos)
    motivacion = random.choices(motivaciones, weights=motiv_weight, k=1)[0]
    horas_estudio = round(max(0, random.gauss(7, 3)), 1)
    asistencia_pct = round(min(100, max(40, random.gauss(85, 10))), 1)

    # nota_final depende de horas_estudio, asistencia y motivacion + ruido
    motiv_bonus = {"Baja": -6, "Media": 0, "Alta": 6}[motivacion]
    base = 40 + horas_estudio * 2.2 + asistencia_pct * 0.25 + motiv_bonus
    nota_final = round(min(100, max(0, base + random.gauss(0, 8))), 1)
    aprobado = "Si" if nota_final >= 61 else "No"

    rows.append([sid, grupo, genero, horas_estudio, asistencia_pct, motivacion, nota_final, aprobado])

with open(os.path.join(OUT, "estudiantes.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "grupo", "genero", "horas_estudio_semana", "asistencia_pct", "motivacion", "nota_final", "aprobado"])
    w.writerows(rows)

print("estudiantes.csv:", len(rows), "filas")

# ---------------------------------------------------------------
# 2. notas_lab.csv — para la lección de fusión (merge) — subconjunto con llave id
#    (no todos los ids de estudiantes tienen nota de laboratorio, y hay un id que
#     no existe en estudiantes.csv -> para ilustrar inner/left/right/outer)
# ---------------------------------------------------------------

ids_estudiantes = [r[0] for r in rows]
sample_ids = random.sample(ids_estudiantes, 45)  # 45 de 60 tienen nota de laboratorio
lab_rows = []
for sid in sample_ids:
    nota_lab = round(min(100, max(0, random.gauss(72, 12))), 1)
    lab_rows.append([sid, nota_lab])

# Agregar 3 ids que NO existen en estudiantes.csv (para mostrar "right"/"outer")
for j in range(1, 4):
    fake_id = f"E{900+j:03d}"
    nota_lab = round(min(100, max(0, random.gauss(72, 12))), 1)
    lab_rows.append([fake_id, nota_lab])

random.shuffle(lab_rows)

with open(os.path.join(OUT, "notas_lab.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "nota_laboratorio"])
    w.writerows(lab_rows)

print("notas_lab.csv:", len(lab_rows), "filas")

# ---------------------------------------------------------------
# 3. notas_por_semana.csv — formato ANCHO, para la lección de reestructuración
#    (Wide to Long / Long to Wide con jReshape) — 15 estudiantes, 3 checkpoints
# ---------------------------------------------------------------

sub_ids = ids_estudiantes[:15]
wide_rows = []
for sid in sub_ids:
    base = random.uniform(55, 85)
    s1 = round(min(100, max(0, base + random.gauss(0, 5))), 1)
    s2 = round(min(100, max(0, base + 4 + random.gauss(0, 5))), 1)
    s3 = round(min(100, max(0, base + 8 + random.gauss(0, 5))), 1)
    wide_rows.append([sid, s1, s2, s3])

with open(os.path.join(OUT, "notas_por_semana.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "semana_2", "semana_4", "semana_6"])
    w.writerows(wide_rows)

print("notas_por_semana.csv:", len(wide_rows), "filas")

# ---------------------------------------------------------------
# 4. encuesta_cruda.csv — dataset "sucio" para la lección de limpieza
#    Encuesta breve de clima de aula, con errores típicos de captura
# ---------------------------------------------------------------

satisf_niveles = ["Nada", "Poco", "Algo", "Bastante", "Mucho"]
genero_variantes_f = ["F", "f", "Femenino", "femenino"]
genero_variantes_m = ["M", "m", "Masculino", "masculino"]

crudo_rows = []
random.seed(7)  # semilla distinta para variar el patrón de "suciedad"

fechas_prueba = ["2026-01-05 08:00:00", "2026-01-06 09:15:00"]  # registros de prueba, antes del inicio real
fecha_inicio_real = "2026-01-10 00:00:00"

for i in range(1, 36):
    id_txt = f"R{i:03d}"

    # edad: algunos vienen como texto "20 anios", algunos vacios, algunos "N/A"
    edad_real = random.randint(16, 45)
    r = random.random()
    if r < 0.10:
        edad_val = ""
    elif r < 0.18:
        edad_val = "N/A"
    elif r < 0.24:
        edad_val = f"{edad_real} anios"
    else:
        edad_val = str(edad_real)

    # genero con variantes inconsistentes
    if random.random() < 0.5:
        genero_val = random.choice(genero_variantes_f)
    else:
        genero_val = random.choice(genero_variantes_m)

    # satisfaccion: algunos vacios
    if random.random() < 0.12:
        satisf_val = ""
    else:
        satisf_val = random.choice(satisf_niveles)

    # fecha de registro: primeras 2 filas son "registros de prueba" anteriores al inicio real
    if i <= 2:
        fecha_val = fechas_prueba[i - 1]
    else:
        dia = random.randint(10, 28)
        hora = random.randint(7, 19)
        minuto = random.randint(0, 59)
        fecha_val = f"2026-01-{dia:02d} {hora:02d}:{minuto:02d}:00"

    # consentimiento: casi todos consienten, un par no
    if random.random() < 0.08:
        consent_val = "No doy mi consentimiento para participar en esta encuesta"
    else:
        consent_val = "Si, doy mi consentimiento"

    # comentario libre, con blancos frecuentes
    comentarios = ["", "", "Buen ambiente", "Falta comunicacion", "", "Todo bien", "Mucho ruido"]
    comentario_val = random.choice(comentarios)

    crudo_rows.append([id_txt, edad_val, genero_val, satisf_val, fecha_val, consent_val, comentario_val])

# Insertar una fila duplicada exacta a proposito (para la leccion de limpieza)
crudo_rows.append(crudo_rows[10])

with open(os.path.join(OUT, "encuesta_cruda.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id_texto", "edad", "genero", "satisfaccion", "fecha_registro", "consentimiento", "comentario"])
    w.writerows(crudo_rows)

print("encuesta_cruda.csv:", len(crudo_rows), "filas")
