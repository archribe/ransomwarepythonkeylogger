"""Recria os arquivos de teste do laboratorio e limpa chave e nota de resgate."""

from pathlib import Path

PASTA = Path(__file__).resolve().parent
ALVO = PASTA / "test_files"

ARQUIVOS = {
    "senhas.txt": "senha1: DIO_2025@hackers!@#\n",
    "dados_confidenciais.txt": (
        "DADOS FICTICIOS — laboratorio educacional DIO\n"
        "Nome: Usuario de Teste\n"
        "E-mail: teste.lab@example.com\n"
        "Observacao: este arquivo existe apenas para ser criptografado "
        "e restaurado no desafio.\n"
        "Nao contem dados reais de nenhuma pessoa.\n"
    ),
}


def main() -> None:
    ALVO.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in ARQUIVOS.items():
        (ALVO / nome).write_text(conteudo, encoding="utf-8")
        print(f"Arquivo de teste pronto: test_files/{nome}")
    for extra in (PASTA / "chave.key", PASTA / "LEIA_ISSO.txt"):
        if extra.exists():
            extra.unlink()
            print(f"Removido: {extra.name}")
    print("Pasta de laboratorio pronta. Nada fora de test_files foi alterado.")


if __name__ == "__main__":
    main()
