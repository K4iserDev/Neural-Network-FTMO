import pandas as pd
import numpy as np

COL_CARTERA = "Cartera"
COLS_EXT = ['SomaOil','Gold Reaper','Titan','Smart Gold Hunter','UBS nas100','Range Breakout']

def cargar_csv(ruta):
    validate = ["fecha",COL_CARTERA] + COLS_EXT

    df = pd.read_csv(ruta,parse_dates=["fecha"])
    if list(df.columns) != validate:
            raise ValueError("❌ Las listas no coinciden")
    
    if df.isna().any().any():
        raise ValueError("❌The data contains null values.")
    
    if not pd.api.types.is_datetime64_any_dtype(df["fecha"]):
        raise ValueError("❌The date is of object type.")
    
    if df["fecha"].duplicated().any():
       raise ValueError("❌You have duplicate dates")
    
    if not df["fecha"].is_monotonic_increasing:
       raise ValueError("❌ Not increasing data")
    
    


    return df
    

