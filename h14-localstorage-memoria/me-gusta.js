const boton =
  document.querySelector("#boton");
const cuenta =
  document.querySelector("#cuenta");
let total = Number(localStorage.getItem("total"));
cuenta.textContent = total;

boton.addEventListener("click", () => {
  total = total + 1;
  cuenta.textContent = total;
  localStorage.setItem("total", total);
});
