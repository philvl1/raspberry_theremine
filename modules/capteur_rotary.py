from grove.grove_rotary_angle_sensor import GroveRotaryAngleSensor

class CapteurRotary:
    """

    """

    def __init__(
            self,
            canal: int = 0,
            valeur_max: int = 999,
            seuil_silence: int = 2,
            inverser: bool = False,
            ):
        """

        """
        self.canal = canal
        self.valeur_max = valeur_max
        self.seuil_silence = seuil_silence 
        self.inverser = inverser
        self.capteur = GroveRotaryAngleSensor(self.canal)

    def lire_valeur_brute(self) -> int:
        """

        """

        return self.capteur.value

    def lire_volume(self) -> int:
        """

        """
        valeur = self.lire_valeur_brute()
        ratio = max(0.0, min(1.0, valeur/self.valeur_max))

        if self.inverser:
            ratio = 1 - ratio

        volume = round(ratio*100)

        if volume <= self.seuil_silence:
            return 0 

        return volume
