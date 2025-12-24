import os
import pandas as pd
import pyarrow.parquet as pq

def cargar_y_limpiar_datos(ruta_archivo):
    """Lee el archivo Parquet y prepara los datos base."""
    print(f"Leyendo archivo: {ruta_archivo}...")
    
    # 1. Validar columnas existentes
    archivo_parquet = pq.ParquetFile(ruta_archivo)
    columnas_en_archivo = archivo_parquet.schema.names
    
    # 2. Definir columnas base
    columnas_a_leer = ['tpep_pickup_datetime', 'PULocationID']
    
    # 3. Verificar coordenadas (retrocompatibilidad)
    tiene_lat_long = 'pickup_latitude' in columnas_en_archivo
    if tiene_lat_long:
        columnas_a_leer.extend(['pickup_latitude', 'pickup_longitude'])

    # 4. Carga de datos
    df = pd.read_parquet(ruta_archivo, columns=columnas_a_leer)
    
    # 5. Transformaciones iniciales
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df = df.rename(columns={'PULocationID': 'vehicle_id'})
    
    # 6. Manejo de coordenadas
    if tiene_lat_long:
        df = df.rename(columns={
            'pickup_latitude': 'ultima_latitud',
            'pickup_longitude': 'ultima_longitud'
        })
    else:
        df['ultima_latitud'] = 0.0
        df['ultima_longitud'] = 0.0
        
    return df

def generar_reporte_ultima_ubicacion(df):
    """Genera 'ultima_ubicacion.csv' con el registro más reciente por vehículo."""
    print("Generando Salida 1: ultima_ubicacion.csv...")
    
    # Obtener el último evento por vehículo
    reporte = (
        df.sort_values('tpep_pickup_datetime')
          .drop_duplicates('vehicle_id', keep='last')
          .rename(columns={'tpep_pickup_datetime': 'ultimo_timestamp'})
    )
    
    columnas_finales = ['vehicle_id', 'ultimo_timestamp', 'ultima_latitud', 'ultima_longitud']
    ruta_salida = os.path.join('outputs', 'ultima_ubicacion.csv')
    
    reporte[columnas_finales].to_csv(ruta_salida, index=False)
    print("✓ Salida 1 guardada.")

def generar_reporte_viajes_por_hora(df):
    """Genera 'viajes_por_hora.csv' con el conteo agrupado por hora."""
    print("Generando Salida 2: viajes_por_hora.csv...")
    
    # Extraer hora y agrupar
    reporte = (
        df['tpep_pickup_datetime']
        .dt.hour
        .value_counts()
        .sort_index()
        .reset_index()
    )
    reporte.columns = ['hora_del_dia', 'total_viajes']
    
    ruta_salida = os.path.join('outputs', 'viajes_por_hora.csv')
    reporte.to_csv(ruta_salida, index=False)
    print("✓ Salida 2 guardada.")

if __name__ == "__main__":
    # Configuración de rutas
    ruta_input = "data/yellow_tripdata_2014-05.parquet"
    os.makedirs('outputs', exist_ok=True)
    
    try:
        datos = cargar_y_limpiar_datos(ruta_input)
        generar_reporte_ultima_ubicacion(datos)
        generar_reporte_viajes_por_hora(datos)
        print("\n¡Proceso finalizado exitosamente!")
    except Exception as e:
        print(f"\n[ERROR]: {e}")