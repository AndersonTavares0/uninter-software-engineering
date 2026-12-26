# Engenharia de Software · UNINTER

Reuni aqui seis projetos que desenvolvi durante a graduação. Os trabalhos de disciplina vão de um cálculo de juros no terminal a uma API de pedidos. Os estudos de front-end ficam em uma seção separada.

> [!IMPORTANT]
> **Use este material para estudar.** Tente resolver a atividade antes de consultar o código. Compare as abordagens e explique o que faria diferente. Não entregue uma solução deste acervo como se fosse sua, mesmo que tenha trocado nomes de variáveis. Se a disciplina permitir reutilização, cite a fonte e identifique suas adaptações. A licença de software não substitui as regras da avaliação.

## Trabalhos de disciplina

| Ano | Disciplina | O que experimentar |
| --- | --- | --- |
| 2026 | [Desenvolvimento Web Back-End](disciplinas/desenvolvimento-web-back-end/baozistore-api/README.md) | Cadastre um cliente e um produto, depois crie um pedido na **Baozi Store**. A API usa Java 21, Spring Boot e um banco H2 em memória. |
| 2026 | [Linguagem de Programação Aplicada](disciplinas/linguagem-de-programacao-aplicada/README.md) | Jogue as cinco fases de **Invasão por Engano** ou explore os [scripts que geram os sons e as imagens](disciplinas/linguagem-de-programacao-aplicada/tools/). |
| 2025 | [Lógica de Programação e Algoritmos](disciplinas/logica-de-programacao/README.md) | Compare condições de parcelamento, simule pedidos de marmitas e camisetas ou gerencie um cadastro de funcionários em Python. |

## Primeiro exercício em um minuto

Com Python 3.12 ou superior, abra o terminal na raiz do repositório e execute

```sh
python disciplinas/logica-de-programacao/questao1.py
```

Digite `100` para o valor do pedido e `4` para o número de parcelas. O programa aplica 4% de juros e mostra **quatro parcelas de R$ 26,00**, totalizando **R$ 104,00**. Repita com três parcelas para ver a faixa sem juros.

## Como verificar os projetos

| Projeto | Pasta de trabalho | Comando |
| --- | --- | --- |
| Baozi Store | [API](disciplinas/desenvolvimento-web-back-end/baozistore-api/) | Com JDK 21, rode `./mvnw verify` ou `.\mvnw.cmd verify` no PowerShell. |
| Invasão por Engano | [Jogo](disciplinas/linguagem-de-programacao-aplicada/) | Em um ambiente virtual com Python 3.12, rode `python -m pip install -r requirements.txt` e depois `python src/jogo.py --selftest`. Para jogar, omita `--selftest`. |

## Estudos de front-end

Abra o arquivo `index.html` da pasta escolhida no navegador.

- [Calculadora de IMC](projetos/calculadora-imc/) — conversão de centímetros em metros e classificação do resultado.
- [Calculadora simples](projetos/calculadora-simples/) — operações aritméticas e histórico de cálculos.
- [Portfólio acadêmico](projetos/portfolio-academico/) — navegação entre apresentação, formação, projetos e contato.

## Uso e autoria

Os seis projetos têm licenças MIT nas respectivas pastas. Se redistribuir cópias ou partes substanciais, mantenha os avisos de direitos autorais e o texto da licença. Consulte também os [créditos do jogo](disciplinas/linguagem-de-programacao-aplicada/docs/CREDITOS.md).

Exemplo de referência — Anderson Tavares, *Baozi Store*, neste repositório, com o link permanente do commit consultado.

[Contribuição](CONTRIBUTING.md) · [Governança](GOVERNANCE.md) · [Conduta](CODE_OF_CONDUCT.md) · [Segurança](SECURITY.md) · [Licença MIT](LICENSE) · [Créditos](THIRD_PARTY_NOTICES.md)
