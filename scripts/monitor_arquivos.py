#!/usr/bin/env python3
"""
monitor_arquivos.py - Detector de alteracao de arquivos em massa
----------------------------------------------------------------
FERRAMENTA DEFENSIVA. Uso educacional em maquina propria/laboratorio.

Ransomware costuma modificar/renomear MUITOS arquivos em pouco tempo.
Este script faz "polling" de uma pasta e dispara um alerta se o numero
de arquivos alterados em uma janela curta passar de um limite.

Nao depende de bibliotecas externas. NAO altera nenhum arquivo.

Uso:
    python3 monitor_arquivos.py /caminho/para/pasta [limite]
"""
import os
import sys
import time

INTERVALO = 2       # segundos entre as varreduras
LIMITE_PADRAO = 10  # arquivos alterados na janela para disparar alerta


def snapshot(pasta: str) -> dict:
    """Mapa {caminho: mtime} de todos os arquivos (recursivo)."""
    estado = {}
    for raiz, _dirs, arquivos in os.walk(pasta):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            try:
                estado[caminho] = os.path.getmtime(caminho)
            except OSError:
                pass
    return estado


def comparar(antes: dict, agora: dict) -> int:
    """Conta arquivos novos ou com mtime alterado."""
    mudancas = 0
    for caminho, mtime in agora.items():
        if caminho not in antes or antes[caminho] != mtime:
            mudancas += 1
    return mudancas


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    pasta = sys.argv[1]
    limite = int(sys.argv[2]) if len(sys.argv) > 2 else LIMITE_PADRAO
    if not os.path.isdir(pasta):
        print(f"[erro] pasta inexistente: {pasta}")
        sys.exit(1)

    print(f"[*] Vigiando '{pasta}' | limite = {limite} alteracoes/{INTERVALO}s")
    print("[*] Ctrl+C para parar.")
    anterior = snapshot(pasta)
    try:
        while True:
            time.sleep(INTERVALO)
            atual = snapshot(pasta)
            n = comparar(anterior, atual)
            if n >= limite:
                print(f"\n[!!!] ALERTA: {n} arquivos alterados em {INTERVALO}s!")
                print("      Padrao compativel com ransomware. Isole a maquina e investigue.")
            else:
                print(f"[ok] {n} alteracao(oes) na janela", end="\r", flush=True)
            anterior = atual
    except KeyboardInterrupt:
        print("\n[*] Monitoramento encerrado pelo usuario.")


if __name__ == "__main__":
    main()
