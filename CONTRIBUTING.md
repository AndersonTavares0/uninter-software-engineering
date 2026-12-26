# Como contribuir

Aceito correções reproduzíveis, melhorias de acessibilidade, documentação e testes. Para propor uma mudança de escopo, abra uma issue antes de implementar. Não envie soluções de avaliações em andamento, enunciados restritos ou dados pessoais.

1. Crie uma branch a partir de main. Se não tiver acesso de escrita, use um fork.
2. Preserve o objetivo didático do exercício. Descreva o erro e o resultado esperado com dados fictícios.
3. Siga o [roteiro de testes](.agent/README.md). Para rodar o verificador da raiz, instale Playwright com `python -m pip install playwright`, execute `python -m playwright install chromium` e rode `python .github/verificar.py`.
4. Abra uma PR com título como `fix: corrigir arredondamento do parcelamento`. Identifique a disciplina e os testes executados.

Envie apenas conteúdo que possa licenciar nos termos da [MIT](LICENSE). Consulte a [governança](GOVERNANCE.md), o [código de conduta](CODE_OF_CONDUCT.md) e a [política de segurança](SECURITY.md).
