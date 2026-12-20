#!/usr/bin/env python3
"""
checa_persistencia.py - Inspetor de pontos de persistencia (Windows)
--------------------------------------------------------------------
FERRAMENTA DEFENSIVA e SOMENTE LEITURA. Uso educacional em maquina propria.

Malwares (incluindo keyloggers) precisam "sobreviver" a reinicializacoes.
Para isso, se registram em locais de inicializacao automatica. Este script
LISTA esses locais para inspecao humana. Ele NAO remove e NAO altera nada --
apenas mostra o que esta configurado para iniciar com o sistema.

Compare a saida com o que voce reconhece: entradas desconhecidas merecem
investigacao (pesquise o nome/caminho do executavel).

Uso (no Windows):
    python checa_persistencia.py
"""
import os
import subprocess
import sys


def secao(titulo: str) -> None:
    print("\n" + "=" * 60)
    print(f" {titulo}")
    print("=" * 60)


def checar_registro() -> None:
    """Le as chaves 'Run' do registro (inicializacao automatica)."""
    secao("Chaves de inicializacao do Registro (Run)")
    try:
        import winreg
    except ImportError:
        print("[info] winreg indisponivel (nao esta no Windows). Pulando.")
        return

    locais = [
        (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run"),
        (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\Run"),
    ]
    for hive, subchave in locais:
        nome_hive = "HKCU" if hive == winreg.HKEY_CURRENT_USER else "HKLM"
        print(f"\n-> {nome_hive}\\{subchave}")
        try:
            with winreg.OpenKey(hive, subchave) as chave:
                i = 0
                while True:
                    try:
                        nome, valor, _ = winreg.EnumValue(chave, i)
                        print(f"   [{nome}] = {valor}")
                        i += 1
                    except OSError:
                        break
                if i == 0:
                    print("   (vazio)")
        except FileNotFoundError:
            print("   (chave nao encontrada)")
        except PermissionError:
            print("   (sem permissao - rode como admin para HKLM)")


def checar_startup() -> None:
    """Lista a pasta de Inicializacao do usuario."""
    secao("Pasta de Inicializacao (Startup)")
    appdata = os.environ.get("APPDATA", "")
    if not appdata:
        print("[info] APPDATA indisponivel (nao esta no Windows). Pulando.")
        return
    pasta = os.path.join(
        appdata, r"Microsoft\Windows\Start Menu\Programs\Startup"
    )
    print(f"-> {pasta}")
    if os.path.isdir(pasta):
        itens = os.listdir(pasta)
        if itens:
            for item in itens:
                print(f"   {item}")
        else:
            print("   (vazio)")
    else:
        print("   (pasta nao encontrada)")


def checar_tarefas() -> None:
    """Lista tarefas agendadas (somente leitura, via schtasks)."""
    secao("Tarefas Agendadas (amostra)")
    if os.name != "nt":
        print("[info] schtasks disponivel apenas no Windows. Pulando.")
        return
    try:
        saida = subprocess.run(
            ["schtasks", "/query", "/fo", "LIST"],
            capture_output=True, text=True, timeout=30,
        )
        linhas = [l for l in saida.stdout.splitlines() if "TaskName" in l]
        for l in linhas[:40]:
            print(f"   {l.strip()}")
        print(f"\n   Total de tarefas listadas: {len(linhas)}")
        print("   (revise nomes/caminhos que nao reconhecer)")
    except Exception as e:  # noqa: BLE001
        print(f"   [info] nao foi possivel consultar schtasks: {e}")


def main() -> None:
    print("Inspetor de persistencia - SOMENTE LEITURA")
    print("Nada sera alterado. Revise as entradas desconhecidas manualmente.")
    if os.name != "nt":
        print("\n[aviso] Este script e focado em Windows; fora dele a saida sera limitada.")
    checar_registro()
    checar_startup()
    checar_tarefas()
    print("\n[*] Inspecao concluida.")


if __name__ == "__main__":
    main()
