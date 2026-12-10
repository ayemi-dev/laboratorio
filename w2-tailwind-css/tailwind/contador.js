// El mismo contador en las dos tarjetas
const boton = document.querySelector('#boton');
const cuenta = document.querySelector('#cuenta');

boton.addEventListener('click', () => {
  cuenta.textContent = Number(cuenta.textContent) + 1;
});
