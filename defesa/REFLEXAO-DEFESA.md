# Reflexao sobre defesa

Este texto fecha o desafio: o ransomware e o keylogger simulados existem para mostrar o mecanismo, nao para serem usados. Abaixo esta o que cada parte do laboratorio ensina sobre protecao, com as medidas pedidas no enunciado (antivirus, firewall, sandbox e conscientizacao) e o que mais impede o mesmo golpe no mundo real.

## O que o ransomware simulado faz, e como se defender

O script gera uma chave simetrica com Fernet (AES-128 + HMAC), le cada arquivo de `test_files`, grava o texto cifrado no lugar e deixa uma nota pedindo resgate. Um ransomware real faz a mesma coisa em Documentos, Area de Trabalho e discos de rede, apaga as copias de sombra e esconde a chave no servidor do criminoso. Aqui a chave fica em `chave.key` de proposito, para o laboratorio poder restaurar os arquivos.

Defesa que realmente funciona contra extorsao:

- **Backup offline ou imutavel.** A regra 3-2-1: tres copias, dois tipos de midia, uma fora do alcance do computador infectado (nuvem com versionamento que o malware nao consiga apagar, ou disco que nao fica plugado). Sem backup, a vitima depende da sorte. Pagar o resgate financia o crime e nao garante a chave.
- **Menor privilegio.** O usuario do dia a dia nao deve ser administrador. Criptografar o disco inteiro e desligar a restauracao do sistema exige permissao alta.
- **Antivirus e EDR atualizados.** Eles nao "entendem" so a extensao `.exe`. Detectam comportamento: muitos arquivos reescritos em segundos, extensao nova, nota de resgate, processo apagando shadow copies (`vssadmin`, `wbadmin`). O laboratorio usa Python e Fernet, que um antivirus pode ou nao marcar; um binario empacotado e ofuscado cai com mais frequencia em assinatura e em heuristica.
- **Firewall.** Nao desfaz a criptografia que ja aconteceu, mas corta o canal pelo qual o malware baixa a chave publica do atacante ou avisa o painel de comando. Bloquear saida desnecessaria e revisar alertas de conexao nova reduz o estrago e ajuda a investigacao.
- **Patch e macro desligada.** A entrada classica continua sendo anexo de e-mail, crack de software e pendrive. Office com macro desabilitada e sistema atualizado fecham as portas que o verme e o ransomware usam para chegar antes da criptografia.
- **Plano de resposta.** Isolar a maquina da rede, nao desligar as pressas se a equipe forense pedir a memoria, restaurar do backup limpo, trocar senhas a partir de outro aparelho. Nunca seguir a nota de resgate.

Como reconhecer o que este laboratorio produz, se aparecer fora da pasta de teste: arquivo `LEIA_ISSO.txt`, `chave.key` ao lado de scripts Python, e arquivos cujo conteudo comeca com o token `gAAAA` (prefixo tipico do Fernet). Isso e pista de aula, nao de um grupo criminoso sofisticado — mas o efeito local nos arquivos de teste e o mesmo: sem a chave, o texto original nao volta.

## O que o keylogger simulado faz, e como se defender

`keylogger.py` registra teclas em `log.txt` com a biblioteca `pynput`, que instala um gancho de teclado. A versao `.pyw` so esconde a janela preta no Windows; o processo `pythonw.exe` continua na lista de processos e o arquivo de log continua na pasta. A versao de e-mail usa `smtplib` no Gmail (porta 587, STARTTLS) e, neste projeto, recusa enviar para qualquer endereco que nao seja a propria conta.

Defesa:

- **Antivirus com protecao de comportamento.** Gancho de teclado global, feito por processo que nao e o sistema, e um sinal classico de spyware. Nao se desativa o antivirus "so para o trabalho de escola passar". Se o Defender alertar, o caminho certo e estudar o alerta, nao criar exclusao permanente.
- **Firewall e conta de e-mail.** Saida SMTP inesperada para `smtp.gmail.com` a partir de `python.exe` merece alerta. Senha de app do Google e uma senha alternativa: se vazar no codigo, vira acesso ao e-mail. Por isso este repositorio le a senha so do ambiente, o `.env` esta no `.gitignore` e a orientacao e apagar a senha de app no fim. Verificacao em duas etapas continua obrigatoria; a senha de app nao a substitui.
- **Sandbox e maquina virtual.** O lugar de executar codigo que mexe em arquivo ou teclado e um ambiente descartavel: VirtualBox, uma VM do laboratório, ou pelo menos uma pasta isolada com arquivos ficticios — exatamente como `test_files`. Snapshot antes de rodar, volta o snapshot depois. Sandbox (Windows Sandbox, navegador, visualizador de anexo) abre o arquivo suspeito sem entregar o sistema real.
- **Conscientizacao.** O keylogger mais comum nao e um `.py` da aula. E pagina falsa de banco, anexo "curriculo" e programa pirata. A pessoa instala porque o arquivo parece util (cavalo de Troia). Treinar para checar remetente, passar o mouse no link, nao digitar senha em site sem o cadeado e o dominio certo, e desconfiar de urgencia ("sua conta sera bloqueada").
- **Senha e segundo fator.** Teclado virtual do banco, gerenciador de senhas (cola a senha sem digitar tudo) e MFA por aplicativo ou chave fisica reduzem o valor do que o keylogger gravou. SMS e melhor que nada e pior que um aplicativo autenticador.
- **Olhar o que esta rodando.** Gerenciador de Tarefas, `Get-Process python*` no PowerShell, ou `ps` no Linux. Processo Python que a pessoa nao abriu, mais um `.txt` crescendo com texto digitado, e a assinatura desta simulacao. Persistencia de malware real (pasta Inicializar, chave `Run` do Registro, tarefa agendada) nao foi implementada aqui; e justamente o que um analista procura depois do primeiro alerta.

## Antivirus, firewall, sandbox e pessoa: como as quatro camadas se completam

| Camada | O que pega neste cenario | O que nao pega sozinha |
| --- | --- | --- |
| Antivirus | Binario conhecido, comportamento de criptografar em massa, gancho de teclado | Script novo, escrito na hora, rodando numa pasta liberada |
| Firewall | Callback do ransomware, SMTP do keylogger, painel de comando | Criptografia 100% local, sem rede |
| Sandbox / VM | Execucao segura para estudar o arquivo; snapshot desfaz o dano | O clique no computador principal, fora da VM |
| Conscientizacao | Nao abrir o anexo, nao desligar a protecao, nao pagar resgate, nao digitar senha real no laboratorio | Malware que entra por vulnerabilidade sem clique (menos comum no usuario domestico, comum em servidor sem patch) |

Nenhuma camada substitui as outras. O ransomware desta aula nao precisa de rede para cifrar `test_files`; o firewall nao impediria isso. O backup impediria o prejuizo. O keylogger sem e-mail nao atravessa o firewall; o antivirus e o habito de nao executar arquivo desconhecido impedem a instalacao.

## O que este repositorio recusa fazer

De proposito, para continuar sendo estudo e nao ferramenta:

- nao varre `C:\`, Documentos, Area de Trabalho nem a pasta do usuario;
- nao apaga backup, ponto de restauracao nem a chave;
- nao entra na inicializacao do sistema, nao se copia para AppData e nao se disfarca de atualizacao;
- nao manda tecla para e-mail de terceiro — so para a mesma conta, com confirmacao `LAB_CONSENT=SIM`;
- nao traz senha, carteira de criptomoeda nem instrucao para furar antivirus.

Usar qualquer parte disto fora de arquivo de teste, na propria maquina de uso diario ou no computador de outra pessoa, pode ser crime (acesso indevido, interceptacao de comunicacao, dano a dado). O desafio permite adaptar o exemplo. A adaptacao escolhida foi deixar o mecanismo visivel e a restauracao garantida.

## Conclusao

Ransomware sequestra a disponibilidade do arquivo. Keylogger sequestra o segredo que a pessoa digita, e o e-mail automatico e so o canal de saida. Os dois abusam de uma brecha tecnica pequena (ler e escrever arquivo; ouvir o teclado) e de uma brecha humana grande (abrir o arquivo, digitar a senha no lugar errado, desligar o antivirus, nao ter backup).

A pratica deste repositorio mostra os dois lados do mesmo codigo: `ransomware.py` torna o texto ilegivel, `descriptografar.py` prova que a chave devolve o original, `keylogger.py` mostra o que um gancho enxerga, e a versao de e-mail mostra por que uma senha de app no fonte e um incidente. A defesa nao e um produto unico. E backup testado, conta sem privilegio de admin, antivirus ligado, firewall sem exclusao eterna, experimento dentro de sandbox e a decisao de nao executar o que chegou de surpresa.
