// Parpadeo con Arduino (C++): LED en el pin 2.
int vuelta = 0;

void setup() {
  Serial.begin(115200);
  pinMode(2, OUTPUT);
}

void loop() {
  vuelta++;
  digitalWrite(2, vuelta % 2);
  Serial.print("Vuelta ");
  Serial.print(vuelta);
  Serial.print(" LED: ");
  Serial.println(vuelta % 2);
  delay(500);
}
