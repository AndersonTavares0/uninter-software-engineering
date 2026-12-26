# Engenharia de Software · UNINTER

Este acervo acompanha minha graduação em Engenharia de Software. Comecei com programas de terminal em Python, apliquei a linguagem em um jogo 2D e desenvolvi uma API REST com Java e Spring Boot.

## Trabalhos por disciplina

| Ano | Disciplina | Entrega |
| --- | --- | --- |
| 2025 | [Lógica de Programação](disciplinas/logica-de-programacao/) | Quatro exercícios sobre parcelamento, pedidos de marmitas, produção de camisetas e cadastro de funcionários. |
| 2026 | [Linguagem de Programação Aplicada](disciplinas/linguagem-de-programacao-aplicada/) | Invasão por Engano, jogo de cinco fases com gráficos e sons gerados por código em Python e Pygame. |
| 2026 | [Desenvolvimento Web Back-End](disciplinas/desenvolvimento-web-back-end/baozistore-api/) | Baozi Store, API de clientes, produtos e pedidos com Java 21, Spring Boot, JPA e testes de integração. |

## Como executar

Abra um terminal na pasta da atividade escolhida.

- **Lógica** — execute `python questao1.py`. Troque o número de 1 a 4 para selecionar outro exercício.
- **Jogo** — use Python 3.12 em um ambiente virtual. Instale as dependências com `python -m pip install -r requirements.txt` e execute `python src/jogo.py`. Use `python src/jogo.py --selftest` para simular uma partida.
- **API** — com o JDK 21, execute `./mvnw verify` ou `.\mvnw.cmd verify` no PowerShell. Para iniciar o serviço local com H2, substitua `verify` por `spring-boot:run`.

## Estudos complementares de front-end

Abra o arquivo `index.html` de cada pasta no navegador.

- [Calculadora de IMC](projetos/calculadora-imc/) trabalha com conversão de unidades e classificação do resultado.
- [Calculadora simples](projetos/calculadora-simples/) explora operações aritméticas e histórico de cálculos.
- [Portfólio acadêmico](projetos/portfolio-academico/) registra meus primeiros estudos de navegação e apresentação em HTML, CSS e JavaScript.

## Histórico

Reuni seis repositórios neste acervo. A versão pública usa dados fictícios nos exercícios e exemplos de API. A revisão de privacidade alterou os identificadores de commits. As datas indicam o ano dos trabalhos, sem atribuir semestre quando não há registro.
