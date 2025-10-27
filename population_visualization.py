import plotly.graph_objects as go
import numpy as np

def create_population_visualization(year_data, all_data, year):
    size_data = year_data['population']
    sizes = np.sqrt(size_data) * 0.25
    
    color_data = np.log10(year_data['population'].replace(0, 1))
    color_min = np.log10(all_data['population'].replace(0, 1).min())
    color_max = np.log10(all_data['population'].replace(0, 1).max())
    
    trace = go.Scattergeo(
        locations=year_data['iso_code'],
        text=year_data['country'] + '<br>Population: ' + 
             year_data['population'].apply(lambda x: f"{x:,.0f}").astype(str) +
             '<br>Year: ' + year_data['year'].astype(str),
        mode='markers',
        marker=dict(
            size=sizes,
            color=color_data,
            colorscale='Rainbow',
            cmin=color_min,
            cmax=color_max,
            colorbar=dict(
                title="Population (log scale)",
                thickness=25,
                len=0.8,
                tickvals=np.log10([1e5, 1e6, 1e7, 1e8, 5e8, 1e9]),
                ticktext=['100K', '1M', '10M', '100M', '500M', '1B']
            ),
            line=dict(width=1, color='white'),
            sizemode='area',
            sizemin=8,
            opacity=0.85
        ),
        name='🌍 Population'
    )
    
    return trace

def get_population_view_config():
    return {
        'label': 'Population',
        'size_column': 'population',
        'color_column': 'population',
        'size_title': 'Population',
        'color_title': 'Population (log scale)',
        'title': 'Global Population Distribution (1960–2023)',
        'colorscale': 'Rainbow',
        'log_scale': True,
        'size_multiplier': 0.25
    }