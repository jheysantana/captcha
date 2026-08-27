// pega o elemento do botão de verificar do HTML
const verificar = document.getElementById("verificar");

// pega o elemento da mensagem do HTML
const mensagem = document.getElementById("mensagem");

// pega a parte onde o vídeo vai aparecer
const videoContainer = document.getElementById("videoContainer");

// pega a parte onde o quiz vai aparecer
const quiz = document.getElementById("quiz");

// pega a tela de parabéns
const parabens = document.getElementById("parabens");

// variável que vai guardar o player do YouTube
let player;

// essa função é chamada automaticamente quando a API do YouTube estiver pronta
function onYouTubeIframeAPIReady() {

    player = new YT.Player("video", {

        events: {

            // funciona quando o estado do vídeo muda
            onStateChange: function(event) {

                // 0 significa que o vídeo terminou
                if (event.data === YT.PlayerState.ENDED) {

                    // esconde o vídeo
                    videoContainer.style.display = "none";

                    // mostra o quiz
                    quiz.style.display = "block";

                    // muda a mensagem
                    mensagem.innerText = "Agora prove que você prestou atenção!";

                }

            }

        }

    });

}


// funciona para quando o botão de verificar é clicado
verificar.addEventListener("click", function () {

    // esconde o botão
    verificar.style.display = "none";

    // mostra o vídeo
    videoContainer.style.display = "block";

    // muda a mensagem
    mensagem.innerText = "Assista ao vídeo até o final!";

    // começa o vídeo
    player.playVideo();

});


// pega o botão de confirmar do quiz
const confirmar = document.getElementById("confirmar");


// funciona quando o usuário clica no botão confirmar
confirmar.addEventListener("click", function () {

    // pega a resposta que o usuário selecionou
    const respostaSelecionada = document.querySelector(
        'input[name="resposta"]:checked'
    );


    // verifica se o usuário escolheu alguma resposta
    if (!respostaSelecionada) {

        mensagem.innerText = "Escolha uma resposta primeiro.";

        return;
    }


    // tenho que fazer um verificador de resposta!!
    if (respostaSelecionada.value === "c") {

        // manda o usuario para a tela de parabens
        window.location.href = "/parabens";

    } else {

        mensagem.innerText = "VIXI TU É ROBO VEI... ";
        // volta para o inicio ai começa tudo de novo , preferia só o return do python 
        setTimeout(function() {
            // mostra o botão de verificar novamente
            verificar.style.display = "block";
            // esconde o quiz
            quiz.style.display = "none";

            // limpa a mensagem
            mensagem.innerText = "";

            // tira a seleção da resposta
            respostaSelecionada.checked = false;

        }, 1000);

    }

});