import pandas as pd
from countries_data import get_continent_mapping, get_non_country_entities

def load_and_prepare_data():
    url = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
    data = pd.read_csv(url)
    
    df = data[["country", "year", "co2_per_capita", "population", "iso_code"]].dropna()
    
    non_countries = get_non_country_entities()
    df = df[~df["country"].isin(non_countries)]
    df = df[df["year"] >= 1960]
    
    df['total_co2'] = df['co2_per_capita'] * df['population']
    
    return df

def add_continent_info(df):
    continent_map = get_continent_mapping()
    df["continent"] = df["country"].map(continent_map).fillna("Other")
    return df