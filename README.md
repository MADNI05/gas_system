1. Capteur MQ-2 → Arduino
Prends ton capteur et connecte :
VCC du MQ-2 → 5V de la carte Arduino Uno
GND du MQ-2 → GND Arduino
A0 du MQ-2 → A0 Arduino
2. LED (alarme)
patte longue (+) → pin 13 Arduino
patte courte (–) → résistance → GND
toujours mettre la résistance (220Ω)

le code arduino

int gasPin = A0;
int ledPin = 13;

int gasValue;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  gasValue = analogRead(gasPin);

  // envoyer seulement le nombre (important pour ROS2)
  Serial.println(gasValue);

  if (gasValue < 200) {
    digitalWrite(ledPin, LOW);
  }
  else if (gasValue < 400) {
    digitalWrite(ledPin, HIGH);
  }
  else {
    digitalWrite(ledPin, HIGH);
  }

  delay(500);
}
Terminal 1
cd ~/gazcap_ws
source install/setup.bash
ros2 run gas_system sensor
Terminal 2
cd ~/gazcap_ws
source install/setup.bash
ros2 run gas_system processing
Terminal 3
cd ~/gazcap_ws
source install/setup.bash
ros2 run gas_system alarm
