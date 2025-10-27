import plotly.graph_objects as go
import numpy as np

def create_total_emissions_visualization(year_data, all_data, year):
    size_data = year_data['total_co2']
    sizes = np.sqrt(size_data) * 0.15
    
    color_data = np.log10(year_data['total_co2'].replace(0, 1))
    color_min = np.log10(all_data['total_co2'].replace(0, 1).min())
    color_max = np.log10(all_data['total_co2'].replace(0, 1).max())
    
    trace = go.Scattergeo(
        locations=year_data['iso_code'],
        text=year_data['country'] + '<br>Total CO₂: ' + 
             year_data['total_co2'].apply(lambda x: f"{x:,.0f} tons").astype(str) +
             '<br>Year: ' + year_data['year'].astype(str),
        mode='markers',
        marker=dict(
            size=sizes,
            color=color_data,
            colorscale='Jet',
            cmin=color_min,
            cmax=color_max,
            colorbar=dict(
                title="Total CO₂ (log scale)",
                thickness=25,
                len=0.8,
                tickvals=np.log10([1e3, 1e5, 1e7, 1e8, 1e9, 1e10]),
                ticktext=['1K', '100K', '10M', '100M', '1B', '10B']
            ),
            line=dict(width=1, color='white'),
            sizemode='area',
            sizemin=8,
            opacity=0.85
        ),
        name='Total CO₂ Emissions'
    )
    
    return trace

def get_total_emissions_view_config():
    return {
        'label': 'Total CO₂ Emissions',
        'size_column': 'total_co2',
        'color_column': 'total_co2',
        'size_title': 'Total CO₂ Emissions',
        'color_title': 'Total CO₂ Emissions (log scale)',
        'title': 'Global Total CO₂ Emissions (1960–2023)',
        'colorscale': 'Jet',
        'log_scale': True,
        'size_multiplier': 0.15
    }