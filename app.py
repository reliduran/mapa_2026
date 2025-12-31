import streamlit as st
import plotly.graph_objects as go
import pytz
from datetime import datetime
import time

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(page_title="Monitor 2026", layout="wide", page_icon="🎉")

# 2. ESTILOS CSS
st.markdown("""
    <style>
    .stApp { background-color: #000000; }
    .block-container { padding-top: 1rem; padding-bottom: 1rem; }
    
    .tabla-monitor {
        width: 100%;
        border-collapse: collapse;
        font-family: 'Courier New', monospace;
        font-size: 16px;
        color: #e0e0e0;
    }
    .tabla-monitor th {
        text-align: left;
        padding: 15px;
        background-color: #111;
        border-bottom: 2px solid #00ffcc;
        color: #00ffcc;
        text-transform: uppercase;
        font-weight: bold;
    }
    .tabla-monitor td {
        padding: 12px;
        border-bottom: 1px solid #222;
        vertical-align: middle;
    }
    .tabla-monitor tr:hover { background-color: #1a1a1a; }
    
    .estado-2026 {
        color: #FFD700;
        font-weight: bold;
        text-shadow: 0 0 10px #FFD700;
        animation: parpadeo 1.5s infinite;
    }
    .estado-2025 { color: #555; }
    
    @keyframes parpadeo {
        0% { opacity: 1; }
        50% { opacity: 0.6; }
        100% { opacity: 1; }
    }
    </style>
    """, unsafe_allow_html=True)

# 3. DATOS FIJOS
CIUDADES = [
    {"nombre": "Kiritimati (Christmas Is.)", "tz": "Pacific/Kiritimati", "lat": 1.87, "lon": -157.4, "color": "#FF00FF"},
    {"nombre": "Auckland", "tz": "Pacific/Auckland", "lat": -36.8, "lon": 174.7, "color": "#00FF00"},
    {"nombre": "Sídney", "tz": "Australia/Sydney", "lat": -33.8, "lon": 151.2, "color": "#FFFF00"},
    {"nombre": "Tokio", "tz": "Asia/Tokyo", "lat": 35.6, "lon": 139.6, "color": "#FF4500"},
    {"nombre": "Beijing", "tz": "Asia/Shanghai", "lat": 39.9, "lon": 116.4, "color": "#FFA500"},
    {"nombre": "Bangkok", "tz": "Asia/Bangkok", "lat": 13.7, "lon": 100.5, "color": "#00FFFF"},
    {"nombre": "Nueva Delhi", "tz": "Asia/Kolkata", "lat": 28.6, "lon": 77.2, "color": "#ADFF2F"},
    {"nombre": "Dubái", "tz": "Asia/Dubai", "lat": 25.2, "lon": 55.2, "color": "#1E90FF"},
    {"nombre": "Moscú", "tz": "Europe/Moscow", "lat": 55.7, "lon": 37.6, "color": "#DC143C"},
    {"nombre": "París / Madrid", "tz": "Europe/Paris", "lat": 48.8, "lon": 2.3, "color": "#FF69B4"},
    {"nombre": "Londres", "tz": "Europe/London", "lat": 51.5, "lon": -0.1, "color": "#FFFFFF"},
    {"nombre": "Río de Janeiro", "tz": "America/Sao_Paulo", "lat": -22.9, "lon": -43.1, "color": "#32CD32"},
    {"nombre": "Nueva York", "tz": "America/New_York", "lat": 40.7, "lon": -74.0, "color": "#00BFFF"},
    {"nombre": "CDMX", "tz": "America/Mexico_City", "lat": 19.4, "lon": -99.1, "color": "#9400D3"},
    {"nombre": "Los Ángeles", "tz": "America/Los_Angeles", "lat": 34.0, "lon": -118.2, "color": "#FF6347"},
    {"nombre": "Honolulu", "tz": "Pacific/Honolulu", "lat": 21.3, "lon": -157.8, "color": "#00FA9A"},
]

def obtener_estado_actual(target_year=2026):
    utc_now = datetime.now(pytz.utc)
    
    # Listas para el mapa
    map_lats = []
    map_lons = []
    map_colors = []
    map_sizes = []
    map_symbols = [] # Nueva lista para guardar la forma (círculo o estrella)
    
    filas_html = ""
    
    for c in CIUDADES:
        try:
            tz = pytz.timezone(c["tz"])
            local = utc_now.astimezone(tz)
            is_new_year = local.year >= target_year
            
            # --- LÓGICA MAPA ---
            map_lats.append(c["lat"])
            map_lons.append(c["lon"])
            map_colors.append(c["color"])
            
            if is_new_year:
                map_sizes.append(18)        # Más grande
                map_symbols.append('star')  # FORMA DE ESTRELLA
            else:
                map_sizes.append(8)         # Normal
                map_symbols.append('circle')# Forma de círculo
            
            # --- LÓGICA TABLA ---
            str_fecha = local.strftime('%Y-%m-%d')
            str_hora = local.strftime('%H:%M:%S')
            
            # Icono ID: Estrella si es 2026, Círculo si es 2025
            if is_new_year:
                # Estrella Unicode del color de la ciudad
                icon_html = f"<span style='color:{c['color']}; font-size:22px; text-shadow:0 0 5px {c['color']};'>★</span>"
                estado = "<span class='estado-2026'>🎉 ¡YA ES 2026!</span>"
            else:
                # Círculo CSS del color de la ciudad
                icon_html = f"<span style='display:inline-block; width:12px; height:12px; background-color:{c['color']}; border-radius:50%; box-shadow:0 0 5px {c['color']};'></span>"
                estado = "<span class='estado-2025'>Esperando...</span>"
            
            filas_html += f"<tr><td style='text-align:center'>{icon_html}</td><td>{c['nombre']}</td><td>{str_fecha}</td><td style='font-family:monospace; font-weight:bold; font-size:1.1em;'>{str_hora}</td><td>{estado}</td></tr>"

        except:
            continue
            
    return map_lats, map_lons, map_colors, map_sizes, map_symbols, filas_html

# 4. LAYOUT PRINCIPAL
st.title("✨ MONITOR GLOBAL: AÑO NUEVO 2026 ✨")

c_mapa = st.empty()
st.markdown("<hr style='border-color: #333;'>", unsafe_allow_html=True)
c_tabla = st.empty()

# 5. BUCLE
while True:
    lats, lons, colors, sizes, symbols, html_rows = obtener_estado_actual()
    
    # --- DIBUJAR MAPA ---
    fig = go.Figure()
    fig.add_trace(go.Scattergeo(
        lon=lons, lat=lats,
        mode='markers',
        marker=dict(
            size=sizes, 
            color=colors, 
            symbol=symbols, # APLICAMOS LOS SÍMBOLOS DINÁMICOS
            line=dict(width=1, color='white'),
            opacity=1
        ),
        hoverinfo='skip'
    ))
    
    fig.update_layout(
        geo=dict(
            projection_type="equirectangular",
            showland=True, landcolor="#151515",
            showocean=True, oceancolor="#050505",
            showcountries=True, countrycolor="#333",
            showcoastlines=False,
            lataxis=dict(showgrid=True, gridcolor="#222"),
            lonaxis=dict(showgrid=True, gridcolor="#222"),
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="black",
        height=450,
        uirevision='constante'
    )
    
    # Renderizado seguro
    try:
        c_mapa.plotly_chart(fig, width="stretch", key=f"mapa_{time.time()}")
    except:
        c_mapa.plotly_chart(fig, use_container_width=True, key=f"mapa_{time.time()}")
    
    # --- DIBUJAR TABLA ---
    tabla_final = f"""<table class="tabla-monitor"><thead><tr><th width="50">ID</th><th>Ubicación</th><th>Fecha</th><th>Hora Local</th><th>Estatus</th></tr></thead><tbody>{html_rows}</tbody></table>"""
    
    c_tabla.markdown(tabla_final, unsafe_allow_html=True)
    
    time.sleep(1)