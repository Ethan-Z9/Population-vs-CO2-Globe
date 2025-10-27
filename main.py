import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

from data_loader import load_and_prepare_data, add_continent_info
from population_visualization import create_population_visualization, get_population_view_config
from per_capita_visualization import create_per_capita_visualization, get_per_capita_view_config
from total_emissions_visualization import create_total_emissions_visualization, get_total_emissions_view_config

def create_multi_view_globe(df):
    fig = go.Figure()
    
    view_configs = [
        get_population_view_config(),
        get_per_capita_view_config(), 
        get_total_emissions_view_config()
    ]
    
    visualization_functions = [
        create_population_visualization,
        create_per_capita_visualization,
        create_total_emissions_visualization
    ]
    
    first_year = df['year'].min()
    initial_data = df[df['year'] == first_year]
    
    for i, (view_config, viz_func) in enumerate(zip(view_configs, visualization_functions)):
        trace = viz_func(initial_data, df, first_year)
        trace.visible = (i == 0)
        fig.add_trace(trace)
    
    frames = []
    for year in sorted(df['year'].unique()):
        year_data = df[df['year'] == year]
        frame_data = []
        
        for viz_func in visualization_functions:
            trace = viz_func(year_data, df, year)
            frame_data.append(trace)
        
        frames.append(go.Frame(
            data=frame_data,
            name=str(year),
            layout=dict(
                title=dict(
                    text=f"{view_configs[0]['title']}<br>Year: {year}",
                    x=0.5,
                    y=0.95
                )
            )
        ))
    
    fig.frames = frames
    
    buttons = []
    for i, view_config in enumerate(view_configs):
        visible = [False] * len(view_configs)
        visible[i] = True
        buttons.append(
            dict(
                label=view_config['label'],
                method='update',
                args=[
                    {'visible': visible},
                    {
                        'title': dict(
                            text=f"{view_config['title']}<br>Year: {first_year}",
                            x=0.5,
                            y=0.95
                        )
                    }
                ]
            )
        )
    
    play_button = dict(
        args=[None, {"frame": {"duration": 500, "redraw": True}, "fromcurrent": True}],
        label="Play",
        method="animate"
    )
    
    pause_button = dict(
        args=[[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate"}],
        label="Pause", 
        method="animate"
    )
    
    fig.update_layout(
        title=dict(
            text=view_configs[0]['title'] + "<br>Year: " + str(first_year),
            x=0.5,
            y=0.95,
            font=dict(size=16)
        ),
        geo=dict(
            showframe=False,
            showcoastlines=True,
            showland=True,
            landcolor='lightgray',
            oceancolor='rgba(100, 149, 237, 0.2)',
            bgcolor='rgba(0, 0, 0, 0)',
            projection_type='orthographic',
            showocean=True
        ),
        height=700,
        margin=dict(r=0, l=0, t=100, b=0),
        updatemenus=[
            dict(
                type="dropdown",
                direction="down",
                x=0.1,
                y=0.95,
                buttons=buttons
            ),
            dict(
                type="buttons",
                direction="left",
                x=0.1,
                y=0.85,
                buttons=[play_button, pause_button]
            )
        ]
    )
    
    fig.update_layout(
        sliders=[{
            "active": 0,
            "currentvalue": {"prefix": "Year: "},
            "steps": [
                {
                    "args": [[str(year)], {"frame": {"duration": 0, "redraw": True}}],
                    "label": str(year),
                    "method": "animate"
                }
                for year in sorted(df['year'].unique())
            ]
        }]
    )
    
    return fig

def main():
    df = load_and_prepare_data()
    df = add_continent_info(df)
    fig = create_multi_view_globe(df)
    fig.show()
    
    save_html = input("Save as HTML? (y/n): ").lower().strip()
    if save_html in ['y', 'yes']:
        filename = "multi_view_global_emissions.html"
        fig.write_html(filename)
        print(f"Saved as '{filename}'")

if __name__ == "__main__":
    main()