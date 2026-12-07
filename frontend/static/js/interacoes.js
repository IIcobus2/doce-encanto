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

  // Finalização: mostra o endereço, a retirada e o resumo da modalidade escolhida.
  var modalidades = document.querySelectorAll('input[name="modalidade"]');
  function mostrarModalidade() {
    var marcada = document.querySelector('input[name="modalidade"]:checked');
    document.querySelectorAll("[data-modalidade]").forEach(function (bloco) {
      bloco.hidden = !marcada || bloco.dataset.modalidade !== marcada.value;
    });
  }
  if (modalidades.length) {
    modalidades.forEach(function (opcao) {
      opcao.addEventListener("change", mostrarModalidade);
    });
    mostrarModalidade();
  }

  // Confirmação das ações irreversíveis e bloqueio do envio duplicado.
  document.querySelectorAll("form").forEach(function (formulario) {
    formulario.addEventListener("submit", function (evento) {
      if (formulario.dataset.confirmar && !window.confirm(formulario.dataset.confirmar)) {
        evento.preventDefault();
        return;
      }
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
