import time
from capteurs.capteur_ultrason import CapteurUltrason


class Theremine:
    """ """

    def __init__(self, capteur_ultrason: CapteurUltrason, delai_boucle: float = 0.05):
        """ """

        self.capteur_ultrason = capteur_ultrason
        self.delai_boucle = delai_boucle
        self.running = False

    def executer_cycle(self) -> None:
        """ """

        distance = self.capteur_ultrason.lire_distance_main()

        if distance is not None:
            print(f"Main détecté à {distance} cm")
        else:
            print(f"Aucune main dans la zone de détection")

    def demarrer(self) -> None:
        """ """

        self.running = True
        print(
            "Thérémine démarré. Approchez votre main du capteur (Ctrl+C pour quitter)"
        )

        try:
            while self.running:
                self.executer_cycle()
                time.sleep(self.delai_boucle)

        except KeyboardInterrupt:
            print("\nInterruption.")

        finally:
            self.arreter()

    def arreter(self) -> None:
        """ """

        self.running = False
        print("Thérémine arrêté")
