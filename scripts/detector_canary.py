#!/usr/bin/env python3
"""
detector_canary.py - Detector de ransomware por arquivos-isca (canary files)
----------------------------------------------------------------------------
FERRAMENTA DEFENSIVA. Uso educacional em maquina propria/laboratorio.

Ideia: ransomware criptografa arquivos em massa. Se colocarmos "iscas"
(arquivos que ninguem deveria tocar) e vigiarmos o hash deles, qualquer
alteracao e um forte indicio de criptografia maliciosa em andamento.

Este script NAO ataca nada: ele apenas cria as iscas e observa.

Uso:
    python3 detector_canary.py /caminho/para/pasta_vigiada
"""
import hashlib
import os
import sys
import time

NUM_ISCAS = 5
INTERVALO = 3  # segundos entre verificacoes
NOMES = [f".canary_{i}.txt" for i in range(NUM_ISCAS)]
CONTEUDO = b"ARQUIVO ISCA - NAO ALTERAR - usado para deteccao de ransomware\n"


def hash_arquivo(caminho: str) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def criar_iscas(pasta: str) -> dict:
    baseline = {}
    for nome in NOMES:
        caminho = os.path.join(pasta, nome)
        with open(caminho, "wb") as f:
            f.write(CONTEUDO)
        baseline[caminho] = hash_arquivo(caminho)
    print(f"[+] {len(NOMES)} arquivos-isca criados em: {pasta}")
    return baseline


def monitorar(baseline: dict) -> None:
    print("[*] Monitorando iscas... (Ctrl+C para parar)")
    while True:
        for caminho, hash_original in baseline.items():
            if not os.path.exists(caminho):
                print(f"\n[!!!] ALERTA: isca REMOVIDA -> {caminho}")
                print("      Possivel atividade de ransomware. Investigue AGORA.")
                return
            if hash_arquivo(caminho) != hash_original:
                print(f"\n[!!!] ALERTA: isca MODIFICADA -> {caminho}")
                print("      Forte indicio de criptografia em massa (ransomware).")
                print("      Acao recomendada: isolar a maquina da rede e acionar o IR.")
                return
        print(".", end="", flush=True)
        time.sleep(INTERVALO)


def main() -> None:
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    pasta = sys.argv[1]
    if not os.path.isdir(pasta):
        print(f"[erro] pasta inexistente: {pasta}")
        sys.exit(1)
    baseline = criar_iscas(pasta)
    try:
        monitorar(baseline)
    except KeyboardInterrupt:
        print("\n[*] Monitoramento encerrado pelo usuario.")


if __name__ == "__main__":
    main()
