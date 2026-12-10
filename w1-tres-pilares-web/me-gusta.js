const boton =
  document.querySelector("#boton");
const cuenta =
  document.querySelector("#cuenta");
let total = 0;

boton.addEventListener("click", () => {
  total = total + 1;
  cuenta.textContent = total;
});
