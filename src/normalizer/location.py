COUNTRY_MAP = {

    "india": "India",

    "ind": "India",

    "in": "India",

}


class LocationNormalizer:

    @staticmethod
    def normalize(location):

        if not location:

            return None

        key = location.strip().lower()

        return COUNTRY_MAP.get(key, location.title())