# Simulando um malware de captura de dados em Python e aprendendo a se proteger

Projeto pratico do desafio de ciberseguranca (DIO). Aqui estao os dois laboratorios pedidos — ransomware simulado e keylogger simulado — e a reflexao de defesa.

**Uso exclusivamente educacional.** Rode somente em arquivos de teste, na sua maquina ou numa maquina virtual. Nao aponte estes scripts para documentos reais, nao deixe o keylogger ativo enquanto digita senha e nao envie teclas para conta de outra pessoa. Uso fora do laboratorio pode ser ilicito.

## Objetivos do desafio

- Entender, na pratica, como um ransomware torna um arquivo ilegivel e como a chave o restaura.
- Entender como um keylogger grava teclas em `.txt`, como a ausencia de console o deixa mais discreto e como o envio por e-mail tira o dado da maquina.
- Relacionar cada comportamento com uma defesa: antivirus, firewall, sandbox e conscientizacao.
- Publicar o estudo num repositorio GitHub, como portfolio.

## Estrutura

```text
simulando-malware-python-dio/
├── README.md
├── COMO-PUBLICAR-NO-GITHUB.md
├── requirements.txt
├── .env.example
├── .gitignore
├── ransomware/
│   ├── preparar_arquivos.py      # recria os arquivos ficticios
│   ├── ransomware.py             # cifra test_files e gera a nota
│   ├── descriptografar.py        # restaura com chave.key
│   ├── verificar_laboratorio.py  # prova automatica do ciclo
│   └── test_files/
│       ├── senhas.txt
│       └── dados_confidenciais.txt
├── keylogger/
│   ├── keylogger.py              # captura local em log.txt
│   ├── keylogger_furtivo.pyw     # sem console no Windows
│   └── keylogger_email.py        # envio so para a propria conta
├── defesa/
│   └── REFLEXAO-DEFESA.md
└── images/
    └── LEIA-ME.md                # quais prints colocar (opcional)
```

## Ambiente

- Python 3.10 ou superior
- [cryptography](https://cryptography.io/) (Fernet) no ransomware
- [pynput](https://pypi.org/project/pynput/) no keylogger
- `smtplib` e `email`, que ja vem com o Python, no envio de e-mail

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Linux ou macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

No Linux, o `pynput` pode pedir permissao de entrada. Se o listener nao receber teclas, rode a sessao grafica local (nao um SSH sem X) ou libere o programa nas configuracoes de acessibilidade.

## 1. Ransomware simulado

A aula pede tres coisas: arquivos de teste, script que criptografa e descriptografa, e mensagem de resgate. E isso que esta pasta faz, com um limite a mais: **so mexe em `ransomware/test_files`**. Link simbolico, arquivo fora dessa pasta, `.py` e `.key` sao ignorados. Antes de cifrar, o script espera a palavra `SIM`.

Arquivos de teste, como no roteiro da aula:

- `senhas.txt` com a linha `senha1: DIO_2025@hackers!@#`
- `dados_confidenciais.txt` com dados claramente ficticios

### Como rodar

```bash
cd ransomware
python preparar_arquivos.py
python ransomware.py
```

Digite `SIM`. O script:

1. Gera `chave.key` (Fernet: AES-128 em CBC com HMAC-SHA256).
2. Le cada arquivo de `test_files` em bytes.
3. Substitui o conteudo pelo token cifrado.
4. Grava `LEIA_ISSO.txt` com o texto de resgate do exemplo da aula, identificado como simulacao.

Para voltar ao texto original:

```bash
python descriptografar.py
```

Para repetir o ciclo do zero (apaga `chave.key` e a nota, regrava os `.txt`):

```bash
python preparar_arquivos.py
```

Prova automatica, sem digitar `SIM`:

```bash
python verificar_laboratorio.py
```

Saida esperada na ultima linha: `LABORATORIO OK: criptografia, nota de resgate e restauracao conferidas.`

### O que observar

Abra `senhas.txt` depois da cifragem: o texto da senha some e aparece um token que comeca com `gAAAA`. Abra `LEIA_ISSO.txt`. Rode a descriptografia e confira que a linha `senha1: DIO_2025@hackers!@#` voltou. Essa ida e volta e o ponto da aula: ransomware nao "quebra" o arquivo, troca o conteudo por um segredo. Quem tem a chave (no crime, o atacante) decide se o dado volta.

A nota gerada reproduz o pedido da aula ("Seus arquivos foram criptografados!", pagamento em bitcoin para o "endereco X") e deixa explicito que nenhum resgate deve ser pago.

## 2. Keylogger simulado

### Captura em arquivo `.txt`

```bash
cd keylogger
python keylogger.py
```

Digite uma frase de teste, por exemplo `laboratorio dio`. Pressione ESC. Abra `log.txt`: as letras estao la, espaco vira espaco, Enter vira quebra de linha, Backspace fica marcado. Teclas modificadoras (Shift, Ctrl, Alt) nao entram no texto, porque o caractere ja chega combinado.

O script precisa ficar em execucao. Fechar a janela ou apertar ESC para o gancho. `log.txt` esta no `.gitignore` para nao subir uma digitacao sua por engano.

### Versao mais furtiva

`keylogger_furtivo.pyw` faz a mesma captura, sem imprimir nada.

No Windows, arquivos `.pyw` abrem com `pythonw.exe` e **nao criam janela de console**. E o passo de furtividade pedido na aula. Limites, de proposito:

- ESC ainda encerra;
- o log continua sendo `keylogger/log.txt`, nao uma pasta escondida do sistema;
- nao ha copia para Inicializar, Registro, tarefa agendada nem outro disco;
- o processo aparece no Gerenciador de Tarefas.

No Linux e no macOS a extensao `.pyw` nao esconde janela. O efeito equivalente da aula, nesses sistemas, e rodar sem ecoar a tecla no terminal — o que este arquivo ja faz. Nao desative antivirus para "deixar passar". Se houver alerta, leia o alerta: ele esta certo em desconfiar de um gancho de teclado.

### Envio automatico por e-mail

`keylogger_email.py` junta o buffer de teclas e envia pelo Gmail a cada 60 segundos (ou o valor de `INTERVALO_SEGUNDOS`). Ao apertar ESC, envia o que ainda nao saiu. O mesmo conteudo e sempre gravado em `log.txt`.

Trava de seguranca deste repositorio, alem do que a aula mostra:

- `LAB_CONSENT` precisa ser `SIM`;
- a senha **nao fica no codigo** — so em variavel de ambiente;
- origem e destino tem de ser **o mesmo e-mail**, uma conta de teste sua.

Conta descartavel, verificacao em duas etapas ligada, senha de app em [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords). Nao use a senha normal do Gmail: o Google bloqueia, e essa senha nao deve aparecer num repositorio.

PowerShell:

```powershell
$env:LAB_CONSENT="SIM"
$env:EMAIL_ORIGEM="seu_teste@gmail.com"
$env:EMAIL_DESTINO="seu_teste@gmail.com"
$env:SENHA_APP="xxxxxxxxxxxxxxxx"
$env:INTERVALO_SEGUNDOS="60"
python keylogger_email.py
```

Linux ou macOS:

```bash
export LAB_CONSENT=SIM
export EMAIL_ORIGEM="seu_teste@gmail.com"
export EMAIL_DESTINO="seu_teste@gmail.com"
export SENHA_APP="xxxxxxxxxxxxxxxx"
export INTERVALO_SEGUNDOS=60
python keylogger_email.py
```

Digite apenas texto de laboratorio. Confira a caixa de entrada da mesma conta: o assunto e `[LAB DIO] Simulacao educacional de keylogger`. Quando terminar, apague a senha de app na conta Google e apague `log.txt` se ele tiver qualquer coisa alem da frase de teste.

O modelo vazio das variaveis esta em `.env.example`. Nao commite um `.env` preenchido.

## 3. Defesa

A reflexao completa, ligando cada tecnica do laboratorio a uma contramedida, esta em [defesa/REFLEXAO-DEFESA.md](defesa/REFLEXAO-DEFESA.md). Resumo:

- **Antivirus:** pega binario conhecido e comportamento (muitos arquivos reescritos, gancho de teclado). Nao se cria exclusao permanente para o laboratorio.
- **Firewall:** nao desfaz cifragem local, mas corta painel de comando e SMTP inesperado. Por isso a versao basica do keylogger, so com `log.txt`, nao depende de rede — e a versao de e-mail ja atravessa a porta 587.
- **Sandbox / maquina virtual:** snapshot antes de executar, arquivos ficticios, pasta `test_files` em vez de Documentos. Se algo sair do combinado, volta o snapshot.
- **Conscientizacao:** o clique no anexo, o programa pirata e a pressa de "desligar o antivirus" sao a entrada. Backup testado (regra 3-2-1) e o que salva quando a cifragem ja aconteceu. Nao se paga resgate.
- **Conta:** usuario sem perfil de administrador, MFA, gerenciador de senhas. Senha de app e segredo: se estiver no fonte, o incidente ja comecou — por isso ela fica fora do Git.

## Como o codigo se relaciona com a aula

| Pedido do desafio | Onde esta |
| --- | --- |
| Criar arquivos de teste | `ransomware/test_files/` e `preparar_arquivos.py` |
| Criptografar e descriptografar | `ransomware.py`, `descriptografar.py`, Fernet |
| Mensagem de resgate | `LEIA_ISSO.txt`, gerado na execucao |
| Captura de teclas em `.txt` | `keylogger/keylogger.py` → `log.txt` |
| Deixar mais furtivo | `keylogger/keylogger_furtivo.pyw` (sem console no Windows) |
| Envio automatico por e-mail | `keylogger/keylogger_email.py` (`smtplib`, a cada 60 s) |
| Reflexao de defesa | `defesa/REFLEXAO-DEFESA.md` |
| README para o GitHub | este arquivo |

Adaptacoes em relacao ao exemplo cru da aula, permitidas pelo enunciado ("adaptar os codigos" e "melhorar as solucoes"):

- a cifragem nao depende da pasta em que o terminal foi aberto e recusa caminho fora de `test_files`;
- confirmacao `SIM` antes de cifrar, e um verificador automatico do ciclo;
- a chave e a senha de e-mail nao sao gravadas no fonte;
- o e-mail de laboratorio so pode ir para a mesma conta que envia;
- ESC encerra o keylogger, para nao ficar um gancho aberto depois da aula.

## Publicar

O passo a passo para criar o repositorio publico e o texto pronto para colar na entrega da DIO estao em [COMO-PUBLICAR-NO-GITHUB.md](COMO-PUBLICAR-NO-GITHUB.md).

Prints sao opcionais. A lista do que fotografar, sem capturar senha nem `chave.key`, esta em [images/LEIA-ME.md](images/LEIA-ME.md).

## Referencias

- Documentacao do Python: [https://docs.python.org/3/](https://docs.python.org/3/)
- Fernet: [https://cryptography.io/en/latest/fernet/](https://cryptography.io/en/latest/fernet/)
- pynput: [https://pypi.org/project/pynput/](https://pypi.org/project/pynput/)
- smtplib: [https://docs.python.org/3/library/smtplib.html](https://docs.python.org/3/library/smtplib.html)
- GitHub: [https://docs.github.com/](https://docs.github.com/)
