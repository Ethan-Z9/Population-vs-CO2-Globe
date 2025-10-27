import plotly.graph_objects as go
import numpy as np

def create_per_capita_visualization(year_data, all_data, year):
    size_data = year_data['co2_per_capita']
    sizes = size_data * 2
    
    co2_data = year_data['co2_per_capita'].replace(0, 0.01)
    color_data = np.log10(co2_data)
    color_min_all = np.log10(all_data['co2_per_capita'].replace(0, 0.01).min())
    color_data_shifted = color_data - color_min_all
    color_max_all = np.log10(all_data['co2_per_capita'].replace(0, 0.01).max())
    color_range_shifted = color_max_all - color_min_all
    
    trace = go.Scattergeo(
        locations=year_data['iso_code'],
        text=year_data['country'] + '<br>CO₂ per capita: ' + 
             year_data['co2_per_capita'].apply(lambda x: f"{x:.2f} tons").astype(str) +
             '<br>Year: ' + year_data['year'].astype(str),
        mode='markers',
        marker=dict(
            size=sizes,
            color=color_data_shifted,
            colorscale='Rainbow',
            cmin=0,
            cmax=color_range_shifted,
            colorbar=dict(
                title="CO₂ per capita (log scale)",
                thickness=25,
                len=0.8,
                tickvals=[0, color_range_shifted/3, 2*color_range_shifted/3, color_range_shifted],
                ticktext=[
                    f"{10**color_min_all:.1f}",
                    f"{10**(color_min_all + color_range_shifted/3):.1f}",
                    f"{10**(color_min_all + 2*color_range_shifted/3):.1f}",
                    f"{10**color_max_all:.1f}"
                ]
            ),
            line=dict(width=1, color='white'),
            sizemode='area',
            sizemin=4,
            opacity=0.85
        ),
        name='CO₂ Per Capita'
    )
    
    return trace

def get_per_capita_view_config():
    return {
        'label': 'CO₂ Per Capita',
        'size_column': 'co2_per_capita',
        'color_column': 'co2_per_capita',
        'size_title': 'CO₂ per capita (tons)',
        'color_title': 'CO₂ per capita (log scale)',
        'title': 'Global CO₂ Emissions Per Capita (1960–2023)',
        'colorscale': 'Rainbow',
        'log_scale': True,
        'size_multiplier': 5
    }