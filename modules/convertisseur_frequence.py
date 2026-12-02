class ConvertisseurFrequence:
    """ """

    def __init__(
        self,
        distance_min: float = 3.0,
        distance_max: float = 45.0,
        freq_min: float = 220.0,  # La 3
        freq_max: float = 880.0,  # La 5
        inverser: bool = True,
    ):
        """ """
        self.distance_min = distance_min
        self.distance_max = distance_max
        self.freq_min = freq_min
        self.freq_max = freq_max
        self.inverser = inverser

    def distance_vers_frequence(self, distance: float) -> float:
        """ """
        # Normaliser entre 0 et 1
        ratio = (distance - self.distance_min) / (self.distance_max - self.distance_min)
        # Borner entre 0 et 1
        ratio = max(0.0, min(1.0, ratio))

        # Inverser pour du plus aigu au plus grave
        if self.inverser:
            ratio = 1.0 - ratio

        # Progression logarithmique
        frequence = self.freq_min * ((self.freq_max / self.freq_min) ** ratio)
        return round(frequence, 1)
