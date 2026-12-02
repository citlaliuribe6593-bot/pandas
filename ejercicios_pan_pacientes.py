import pandas as pd
df = pd.read_csv(r"C:\Users\itzel\Downloads\pandas\pacientes.csv")

# EJERCICIO 4
# a) ¿Cuántos pacientes y cuántas columnas hay?
print("Dimensiones (filas, columnas):", df.shape)
print(f"Hay {df.shape[0]} pacientes y {df.shape[1]} columnas.")

# b) ¿Qué columnas tienen faltantes y cuántos?
faltantes = df.isna().sum()
print("\nb) Columnas con valores faltantes:")
print(faltantes[faltantes > 0])

# c) ¿Qué tipo de dato tiene cada columna?
print("\nc) Tipos de datos de cada columna:")
print(df.dtypes)

# EJERCICIO 5
# Filtrar pacientes con fiebre y taquicardia
alerta = df[(df["temp_c"] >= 38) & (df["fc_lpm"] > 100)]
print(alerta)

# a) y b)
print("\nPacientes en alerta")
print(f"¿Cuántos son?: {len(alerta)}")
print("\nDatos solicitados (id, temp_c, fc_lpm, servicio):")
print(alerta[["id", "temp_c", "fc_lpm", "servicio"]])

# c)
print("\n¿En qué servicios están?")
print(alerta["servicio"].value_counts())

# EJERCICIO 6
# a) Crear la columna imc
df["imc"] = df["peso_kg"] / (df["estatura_m"] ** 2)

# b) Clasificarla: <18.5 bajo peso, 18.5 - 24.9 normal, 25 - 29.9 sobrepeso, >= 30 obesidad
bins = [0, 18.5, 25, 30, float("inf")]
labels = ["bajo peso", "normal", "sobrepeso", "obesidad"]
df["imc_cat"] = pd.cut(df["imc"], bins=bins, labels=labels, right=False)

# c) Contar pacientes por categoría, ¿cuántos quedaron sin imc y por qué?
print("\nConteo por categoría de IMC")
print(df["imc_cat"].value_counts(dropna=False))

nans_imc = df["imc_cat"].isna().sum()
print(
    f"\nQuedaron {nans_imc} pacientes sin IMC por tener datos faltantes (NaN) "
    "en peso_kg o estatura_m."
)

# EJERCICIO 7
resumen = (
    df.groupby("servicio")
    .agg(
        num_pacientes=("id", "count"),
        temp_promedio=("temp_c", "mean"),
        fc_promedio=("fc_lpm", "mean"),
    )
    .round(1)
    .sort_values("fc_promedio", ascending=False)
)

print("\nResumen por servicio")
print(resumen)