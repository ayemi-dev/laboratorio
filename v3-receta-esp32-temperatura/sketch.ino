// Receta: un termómetro con ESP32 y DHT22 (Laboratorio Ayemi, V3)
// Cables: DHT22 pin 1 -> 3V3, pin 2 -> GPIO 4, pin 4 -> GND (el pin 3 no se usa).
// Resistencia de 10 kΩ entre el pin 2 (datos) y el pin 1 (corriente) del sensor.
// Librerías: «DHT sensor library» y «Adafruit Unified Sensor», ambas de Adafruit.

#include <DHT.h>

DHT sensor(4, DHT22);  // datos en GPIO 4, sensor DHT22

void setup() {
  Serial.begin(115200);
  sensor.begin();
  Serial.println("Listo: DHT22 en GPIO 4");
}

void loop() {
  delay(2000);  // el DHT22 pide 2 s entre lecturas
  float temperatura = sensor.readTemperature();
  float humedad = sensor.readHumidity();

  if (isnan(temperatura) || isnan(humedad)) {
    Serial.println("No pude leer el DHT22: revisa los cables");
    return;
  }

  Serial.print("Temperatura: ");
  Serial.print(temperatura, 1);
  Serial.println(" C");
  Serial.print("Humedad: ");
  Serial.print(humedad, 1);
  Serial.println(" %");
}
