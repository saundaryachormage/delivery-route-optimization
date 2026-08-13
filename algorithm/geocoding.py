from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut


geolocator = Nominatim(
    user_agent="delivery-route-optimization",
    timeout=10
)


def geocode_address(address):
    """
    Convert an address or city name into latitude and longitude.
    """

    try:
        location = geolocator.geocode(address)

        if location is None:
            return None

        return location.latitude, location.longitude

    except GeocoderTimedOut:
        print(f"Geocoding timed out for: {address}")
        return None