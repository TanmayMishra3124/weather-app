def validate_city(city_name):
    if not city_name:
        return False
    if not city_name.strip():
        return False
    if not city_name.replace(" ", "").isalpha():
        return False
    return True
