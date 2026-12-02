from grove.grove_ultrasonic_ranger import GroveUltrasonicRanger


class CapteurUltrason:
    """ """

    def __init__(self, pin: int, distance_min: float = 2.0, distance_max: float = 50.0):
        """ """
        self.pin = pin
        self.distance_min = distance_min
        self.distance_max = distance_max
        self._capteur = GroveUltrasonicRanger(self.pin)

    def lire_distance_brute(self) -> float:
        """ """
        return self._capteur.get_distance()

    def lire_distance_main(self) -> float | None:
        """ """
        distance = self.lire_distance_brute()

        if self.distance_min <= distance <= self.distance_max:
            return round(distance, 1)

        return None
