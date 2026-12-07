/* Melhorias progressivas: a aplicação funciona sem este arquivo. */
(function () {
  "use strict";

  // Botão "Mostrar senha".
  document.querySelectorAll('input[type="password"]').forEach(function (campo) {
    var botao = document.createElement("button");
    botao.type = "button";
    botao.className = "btn btn-link px-0";
    botao.textContent = "Mostrar senha";
    botao.setAttribute("aria-controls", campo.id);
    botao.addEventListener("click", function () {
      var mostrar = campo.type === "password";
      campo.type = mostrar ? "text" : "password";
      botao.textContent = mostrar ? "Ocultar senha" : "Mostrar senha";
    });
    campo.insertAdjacentElement("afterend", botao);
  });

  // Evita envio duplicado.
  document.querySelectorAll("form").forEach(function (formulario) {
    formulario.addEventListener("submit", function () {
      var botao = formulario.querySelector('button[type="submit"]');
      if (!botao) {
        return;
      }
      botao.dataset.rotulo = botao.textContent;
      botao.textContent = "Processando...";
      botao.disabled = true;
    });
  });

  // Reabilita os botões quando a página volta do histórico do navegador.
  window.addEventListener("pageshow", function () {
    document.querySelectorAll("button[data-rotulo]").forEach(function (botao) {
      botao.textContent = botao.dataset.rotulo;
      botao.disabled = false;
    });
  });
})();
