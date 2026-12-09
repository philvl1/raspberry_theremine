import RPi.GPIO as GPIO


class SpeakerPlus:
    """ """

    def __init__(self, pin: int):
        """ """

        self.pin = pin
        self.running = False
        self.frequence_courante = 0.0

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.OUT)

        # etat initial
        self.pwm = GPIO.PWM(self.pin, 440)
        self.pwm.start(0)

    def jouer_frequence(self, frequence: float, volume: int = 100) -> None:
        """ """

        if frequence <= 0 or volume <= 0:
            self.couper_son()
            return

        volume_borne = max(0, min(100, volume))
        duty_cycle = (volume_borne / 100) * 50.0

        if not self.running or abs(frequence - self.frequence_courante) >= 0.5:
            self.pwm.ChangeFrequency(frequence)
            self.frequence_courante = frequence

        self.pwm.ChangeDutyCycle(duty_cycle)
        self.running = True

    def couper_son(self) -> None:
        """ """

        if self.running:
            self.pwm.ChangeDutyCycle(0)
            self.running = False

    def nettoyer(self) -> None:
        """ """

        self.couper_son()
        self.pwm.stop()
        GPIO.cleanup(self.pin)
