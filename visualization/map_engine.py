import pandas as pd
import pydeck as pdk

def build_map(prediction_data, map_style):
    """
    Constructs a Pydeck map object from a given tensor payload and map style.
    Returns: pdk.Deck object
    """
    initial_view = pdk.ViewState(latitude=20.5937, longitude=78.9629, zoom=4.2, pitch=40)
    
    if not prediction_data:
        df = pd.DataFrame(columns=['lat', 'lon', 'val', 'color'])
    else:
        df = pd.DataFrame(prediction_data, columns=['lat', 'lon', 'val'])
        def get_color(v):
            v = min(max(v, 15.0), 80.0)
            norm = (v - 15.0) / 65.0
            if norm < 0.5:
                n = norm * 2.0
                return [int(0 + n*58), int(255 - n*132), int(255 - n*42), 180]
            else:
                n = (norm - 0.5) * 2.0
                return [int(58 + n*197), int(123 - n*123), int(213 - n*85), 180]
        df['color'] = df['val'].apply(get_color)
        
    layer = pdk.Layer(
        'ColumnLayer',
        data=df,
        get_position='[lon, lat]',
        get_elevation='val',
        elevation_scale=1500,
        radius=8000,
        get_fill_color='color',
        pickable=True,
        auto_highlight=True
    )
    
    return pdk.Deck(
        layers=[layer],
        initial_view_state=initial_view,
        map_style=map_style,
        map_provider='carto'
    )
