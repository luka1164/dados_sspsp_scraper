import geopandas as gpd
import pandas as pd

def create_geojson(shapefile_path, mapping_excel, output_geojson):
    # Load Geographic data
    gdf = gpd.read_file(shapefile_path)
    
    # Load your Region mapping
    mapping_df = pd.read_excel(mapping_excel)

    # Standardize column names for merging
    # Shapefile usually has NM_MUN or NM_MUNICIP
    gdf = gdf.merge(mapping_df, left_on="NM_MUN", right_on="Município")

    # Dissolve: Merge city boundaries into Region boundaries
    regions_gdf = gdf.dissolve(by="Região", as_index=False)

    # Simplify geometry (makes the file much smaller for web/PowerBI)
    regions_gdf["geometry"] = regions_gdf["geometry"].simplify(tolerance=0.005, preserve_topology=True)

    regions_gdf.to_file(output_geojson, driver="GeoJSON")
    print(f"GeoJSON created: {output_geojson}")

if __name__ == "__main__":
    create_geojson(
        './mapas/SP_Municipios_2024.shp', 
        'regioesecidades_sspsp.xlsx', 
        'regioes_sp_final.geojson'
    )