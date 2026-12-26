# Verificação por projeto

Execute os testes das áreas alteradas. Os comandos de entrada estão no [README principal](../README.md).

| Área | Verificação |
| --- | --- |
| Lógica | Compile os scripts com `python -m compileall -q disciplinas/logica-de-programacao` na raiz. Execute os exercícios alterados e confira os resultados. Para parcelamento, compare três e quatro parcelas sobre 100. |
| Jogo | Execute o autoteste e confira o código de saída. Para mudanças visuais ou de controles, abra o jogo e teste o comportamento alterado. |
| API | Execute a verificação Maven na pasta da API. Confira falhas e testes ignorados no relatório. |
| Calculadoras | Abra a página em um navegador. Confira 2 + 3 = 5 e, para IMC, 70 kg e 175 cm produzem aproximadamente 22,86. |
| Portfólio | Percorra as quatro páginas e verifique links, recursos locais e erros no console. |
| Documentação | Resolva links relativos a partir de cada arquivo e confira os comandos nas pastas indicadas. |

Antes de entregar, revise `git diff --cached` e `git diff --cached --check`. Não inclua caches, ambientes virtuais ou saídas de build. Relate os testes executados e qualquer limitação que tenha impedido a verificação.
