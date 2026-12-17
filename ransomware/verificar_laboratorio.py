"""Prova automatica: prepara, criptografa, confere a nota e restaura."""

import os

import descriptografar
import preparar_arquivos
import ransomware

SENHA = ransomware.PASTA_ALVO / "senhas.txt"


def main() -> None:
    os.environ["CONFIRMAR"] = "SIM"
    preparar_arquivos.main()
    original = SENHA.read_text(encoding="utf-8")
    ransomware.main()
    criptografado = SENHA.read_bytes()
    if original.encode("utf-8") in criptografado:
        raise SystemExit("Falha: o arquivo ainda esta legivel.")
    if not ransomware.NOTA.is_file():
        raise SystemExit("Falha: LEIA_ISSO.txt nao foi criado.")
    if b"criptografados" not in ransomware.NOTA.read_bytes():
        raise SystemExit("Falha: nota de resgate sem o texto da aula.")
    descriptografar.main()
    restaurado = SENHA.read_text(encoding="utf-8")
    if restaurado != original:
        raise SystemExit("Falha: o conteudo restaurado difere do original.")
    print("LABORATORIO OK: criptografia, nota de resgate e restauracao conferidas.")


if __name__ == "__main__":
    main()
