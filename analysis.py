def taux_occupation_voiture(parking):
    """
    Calcule le taux d’occupation d’un parking voiture
    """
    total = parking["totalSpotNumber"]["value"]
    libres = parking["availableSpotNumber"]["value"]

    if total == 0:
        return 0

    occupes = total - libres
    return (occupes / total) * 100


def taux_occupation_velo(station):
    """
    Calcule le taux d’occupation d’une station vélo
    """
    total = station["totalSlotNumber"]["value"]
    velos = station["availableBikeNumber"]["value"]

    if total == 0:
        return 0

    return (velos / total) * 100
