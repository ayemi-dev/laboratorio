const boton = document.querySelector("#boton");
const mensaje = document.querySelector("#mensaje");
let bocados = 0;

boton.addEventListener("click", () => {
  bocados = bocados + 1;
  mensaje.textContent = "¡Provecho! Bocados: " + bocados;
});
