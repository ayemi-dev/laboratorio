// Termómetro: ESP32, DHT22 en el pin 15 y OLED por I2C.
// Laboratorio Ayemi · f12-termometro-oled · Código MIT.
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <DHTesp.h>

Adafruit_SSD1306 oled(128, 64, &Wire, -1);
DHTesp dht;

void renglon(int y, const char* nombre, float valor,
             const char* unidad) {
  oled.setTextSize(1);
  oled.setCursor(0, y);
  oled.print(nombre);
  oled.setTextSize(2);
  oled.setCursor(0, y + 12);
  oled.print(valor, 1);
  oled.print(unidad);
}

void setup() {
  Serial.begin(115200);
  dht.setup(15, DHTesp::DHT22);
  oled.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  oled.setTextColor(SSD1306_WHITE);
  Serial.println("Termometro listo: DHT22 y OLED");
}

void loop() {
  TempAndHumidity d = dht.getTempAndHumidity();
  if (dht.getStatus() != 0) {
    Serial.println(dht.getStatusString());
  } else {
    Serial.printf("Temperatura: %.1f C, ", d.temperature);
    Serial.printf("humedad: %.1f %%\n", d.humidity);
    oled.clearDisplay();
    renglon(0, "Temperatura", d.temperature, " C");
    renglon(36, "Humedad", d.humidity, " %");
    oled.display();
  }
  delay(dht.getMinimumSamplingPeriod());
}
