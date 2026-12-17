"""Restaura os arquivos de test_files usando a chave.key gerada na simulacao."""

from __future__ import annotations

import sys

from cryptography.fernet import Fernet, InvalidToken

from ransomware import (
    PASTA,
    PASTA_ALVO,
    carregar_chave,
    encontrar_arquivos,
)


def descriptografar_arquivo(arquivo, chave: bytes) -> None:
    fernet = Fernet(chave)
    dados = arquivo.read_bytes()
    try:
        original = fernet.decrypt(dados)
    except InvalidToken as erro:
        raise SystemExit(
            f"Nao foi possivel descriptografar {arquivo.name}. "
            "A chave.key nao corresponde a este arquivo."
        ) from erro
    arquivo.write_bytes(original)
    print(f"Restaurado: {arquivo.relative_to(PASTA)}")


def main() -> None:
    chave = carregar_chave()
    arquivos = encontrar_arquivos(PASTA_ALVO)
    if not arquivos:
        print("Nenhum arquivo em test_files.")
        sys.exit(1)
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Arquivos de teste restaurados com sucesso.")


if __name__ == "__main__":
    main()
