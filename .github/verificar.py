"""Verificações executadas na raiz do acervo."""
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

for path in subprocess.check_output(["git", "ls-files", "*.md"], text=True).splitlines():
    doc = Path(path)
    for target in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf8")):
        url = urlsplit(target)
        if not url.scheme and not url.netloc and url.path:
            assert (doc.parent / unquote(url.path)).exists(), (doc, target)

cases = [("100\n4", "104.00"), ("BA\nP\nN", "16.00"), ("MCS\n10\n0", "18.00"), ("4", "Sair")]
for number, (data, expected) in enumerate(cases, 1):
    script = f"disciplinas/logica-de-programacao/questao{number}.py"
    output = subprocess.check_output([sys.executable, script], input=data+"\n", text=True, timeout=10)
    assert expected in output, script

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel=os.getenv("BROWSER_CHANNEL"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://**/*", lambda route: route.abort())
    pages = list(Path("projetos").rglob("*.html"))
    assert len(pages) >= 6
    for doc in pages:
        page.goto(doc.resolve().as_uri())
        assert page.title(), doc
        for link in page.locator("a[href],script[src],img[src],link[href]").all():
            target = link.get_attribute("href") or link.get_attribute("src") or ""
            url = urlsplit(target)
            if not url.scheme and not url.netloc and url.path:
                assert (doc.parent / unquote(url.path)).exists(), (doc, target)
    page.goto(Path("projetos/calculadora-imc/index.html").resolve().as_uri())
    assert round(page.evaluate("calcularIMC(70,175)"), 2) == 22.86
    page.goto(Path("projetos/calculadora-simples/index.html").resolve().as_uri())
    assert page.evaluate("appendNumber('2');appendOperator('+');appendNumber('3');calculate();display.value || display.textContent") == "5"
    assert page.evaluate("appendDot();appendNumber('5');display.textContent") == "0.5"
    assert page.evaluate("clearDisplay();appendNumber('1');appendOperator('/');appendNumber('0');calculate();display.textContent") == "Erro"
    assert page.evaluate("appendNumber('0');reciprocal();display.textContent") == "Erro"
    assert page.evaluate("appendNumber('4');toggleSign();sqrt();display.textContent") == "Erro"
    assert not errors, errors
    browser.close()
