from pyproj import Transformer

BASE_ZONE_N_UTM = 32600
BASE_ZONE_S_UTM = 32700

class WGStoUTM:

    def __init__(self):
        self.epsg_code = None

    def UTM_zone(self, longitude):
        """Determine the Gauss-Kruger zone based on longitude."""
        return int((longitude + 180) / 6) + 1

    def transform_to_UTM(self, latitude, longitude, zone=None):
        """Transform geographical coordinates to Gauss-Kruger (Pulkovo) projection."""
        if zone is None:
            zone = self.UTM_zone(longitude[0])
        # Define the EPSG code for the UTM zone
        base_zone = BASE_ZONE_N_UTM if latitude[0] > 0 else BASE_ZONE_S_UTM
        self.epsg_code = base_zone + zone
        # Create a transformer object
        transformer = Transformer.from_crs("EPSG:4326", f"EPSG:{self.epsg_code}", always_xy=True)
        # Perform the transformation
        x, y = transformer.transform(longitude, latitude)
        return x, y, zone

    def getESPG(self):
        return self.epsg_code
    


# x, y, zone = transform_to_gauss_kruger(latitude, longitude)
# print(f"Gauss-Kruger Coordinates (Zone {zone}): X = {x:.2f}, Y = {y:.2f}")