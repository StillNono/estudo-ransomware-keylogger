# 🛡️ Entendendo Malwares: Ransomware e Keylogger

> Projeto prático do desafio de **Cybersegurança da [DIO](https://www.dio.me/)** — estudo, documentação e análise **defensiva** de duas das ameaças mais comuns do mundo real: **Ransomware** e **Keylogger**. O foco é **compreender o funcionamento, aprender a detectar e dominar as medidas de proteção**.

![Security](https://img.shields.io/badge/Tema-Malware%20Analysis-red)
![Python](https://img.shields.io/badge/Python-defensivo-3776AB?logo=python&logoColor=white)
![Foco](https://img.shields.io/badge/Abordagem-Detec%C3%A7%C3%A3o%20%26%20Defesa-green)
![Ambiente](https://img.shields.io/badge/ambiente-educacional-blue)

---

## ⚠️ Aviso Legal e Ético

> Este repositório tem finalidade **exclusivamente educacional** e aborda ransomware e keyloggers sob a ótica **defensiva** — como funcionam, como são detectados e como mitigá-los.
>
> **Não contém malware funcional, nem código pronto para criptografar arquivos de terceiros ou capturar teclas de forma oculta.** Criar, distribuir ou usar esse tipo de software contra sistemas sem autorização é **crime** (no Brasil, Lei nº 12.737/2012 e Lei nº 14.155/2021, com penas aumentadas para ataques do tipo ransomware). O objetivo aqui é **formar defensores**, não atacantes.
>
> Os scripts incluídos são **ferramentas de defesa** (detecção e monitoramento) e devem rodar apenas em máquinas próprias ou de laboratório.

---

## 📑 Índice

1. [Objetivos de Aprendizagem](#-objetivos-de-aprendizagem)
2. [Conceito: o que é malware](#-conceito-o-que-é-malware)
3. [Parte 1 — Ransomware](#-parte-1--ransomware)
4. [Parte 2 — Keylogger](#-parte-2--keylogger)
5. [Laboratório defensivo (scripts)](#-laboratório-defensivo-scripts)
6. [Boas práticas gerais de proteção](#-boas-práticas-gerais-de-proteção)
7. [Reflexões e aprendizados](#-reflexões-e-aprendizados)
8. [Referências](#-referências)

---

## 🎯 Objetivos de Aprendizagem

- Compreender **como ransomware e keyloggers funcionam** e qual o impacto real de cada um;
- Reconhecer os **vetores de infecção** e as técnicas usadas (mapeadas ao MITRE ATT&CK);
- Saber **detectar** sinais de cada ameaça em um sistema;
- Dominar as **medidas de mitigação e proteção**;
- Documentar o aprendizado de forma clara, usando o **GitHub como portfólio técnico**.

---

## 💡 Conceito: o que é malware

**Malware** (*malicious software*) é qualquer software criado para causar dano, obter acesso não autorizado ou roubar informações. As famílias principais incluem vírus, worms, trojans, spyware, rootkits — e as duas deste estudo:

| Família | O que faz | Objetivo do atacante |
|---|---|---|
| **Ransomware** | Sequestra dados (criptografa) ou bloqueia o sistema | Extorsão financeira (resgate) |
| **Keylogger** | Registra tudo que é digitado | Roubo de credenciais e dados sensíveis |

Ambos são frequentemente entregues pelos mesmos vetores: **phishing**, anexos maliciosos, downloads piratas, pen drives infectados e exploração de vulnerabilidades.

---

## 🔒 Parte 1 — Ransomware

### O que é

Ransomware é um malware que **torna os dados da vítima inacessíveis** — geralmente criptografando os arquivos — e então exige um **resgate** (*ransom*), quase sempre em criptomoeda, em troca da chave de recuperação. É hoje uma das maiores ameaças a empresas, hospitais e órgãos públicos.

### Anatomia de um ataque (cadeia de ataque)

```
┌───────────────┐   ┌───────────────┐   ┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 1. ENTRADA    │──▶│ 2. EXECUÇÃO   │──▶│ 3. PERSIST./  │──▶│ 4. CRIPTO-     │──▶│ 5. RESGATE    │
│               │   │               │   │   PROPAGAÇÃO  │   │   GRAFIA       │   │               │
│ Phishing,     │   │ Payload roda, │   │ Ganha persis- │   │ Cifra arquivos│   │ Exibe nota de │
│ RDP exposto,  │   │ desativa      │   │ tência, se    │   │ e apaga as    │   │ resgate e     │
│ exploit,      │   │ defesas/backup│   │ espalha na    │   │ cópias de     │   │ prazo p/      │
│ anexo         │   │               │   │ rede          │   │ sombra        │   │ pagamento     │
└───────────────┘   └───────────────┘   └───────────────┘   └───────────────┘   └───────────────┘
```

### Como a criptografia funciona (conceitual)

A maioria dos ransomwares modernos usa um **esquema híbrido**, combinando dois tipos de criptografia:

- **Criptografia simétrica (ex.: AES):** rápida, usada para cifrar os arquivos em si. Usa a mesma chave para cifrar e decifrar.
- **Criptografia assimétrica (ex.: RSA):** a chave simétrica (AES) é então cifrada com a **chave pública** do atacante. Só a **chave privada** correspondente — que fica com o criminoso — consegue recuperá-la.

> Resultado: mesmo analisando o malware, a vítima não encontra a chave de decifragem, porque ela está protegida pela chave pública do atacante. É por isso que **pagar o resgate raramente é recomendado** (não há garantia de recuperação, e financia o crime) — a defesa real está no **backup**.

### Tipos de ransomware

| Tipo | Característica |
|---|---|
| **Crypto ransomware** | Criptografa arquivos (o mais comum) |
| **Locker ransomware** | Bloqueia o acesso ao sistema inteiro, sem cifrar arquivos |
| **Double extortion** | Além de cifrar, **rouba** os dados e ameaça vazá-los |
| **RaaS (Ransomware-as-a-Service)** | Vendido/alugado na dark web; democratiza o ataque |

### 🔎 Como detectar

- **Pico anormal de I/O de disco** e uso de CPU (criptografia em massa consome recursos);
- **Renomeação em massa de arquivos** e extensões estranhas (`.locked`, `.crypt`, etc.);
- **Arquivos-isca (canary/honey files)** que são alterados — forte sinal de atividade;
- Aparição de **notas de resgate** (`READ_ME.txt`, `HOW_TO_DECRYPT.html`) em várias pastas;
- Tentativas de **apagar cópias de sombra** (`vssadmin delete shadows`) e desativar o antivírus;
- Soluções de **EDR/antivírus comportamental** que detectam o padrão, não apenas a assinatura.

### 🛡️ Como mitigar e se proteger

- **Backups na regra 3-2-1:** 3 cópias, em 2 mídias diferentes, 1 delas **offline/off-site** (imune ao ransomware);
- **Teste a restauração** dos backups regularmente — backup que não restaura não existe;
- **Princípio do menor privilégio:** usuários sem admin limitam o estrago;
- **Segmentação de rede:** impede a propagação lateral;
- **Patch management:** feche as vulnerabilidades exploradas (ex.: RDP, SMB);
- **Desative/proteja o RDP** e use MFA em acessos remotos;
- **Filtro de e-mail e conscientização** contra phishing (principal porta de entrada);
- **Application whitelisting** e **EDR** com análise comportamental.

---

## ⌨️ Parte 2 — Keylogger

### O que é

Um **keylogger** (registrador de teclas) é um software ou dispositivo que **captura tudo que é digitado** no teclado — senhas, mensagens, números de cartão — e envia (exfiltra) para o atacante. É uma forma de **spyware**, muito usada para roubo de credenciais.

### Tipos de keylogger

| Tipo | Como funciona | Dificuldade de detecção |
|---|---|---|
| **Hardware** | Dispositivo físico entre o teclado e o PC, ou dentro dele | Alta (invisível ao software) |
| **Software — user mode (API hooking)** | Usa funções do SO para "escutar" eventos de teclado | Média |
| **Software — kernel/driver** | Opera em nível de kernel, muito furtivo (rootkit) | Muito alta |
| **Form grabber** | Captura dados de formulários no navegador antes do envio | Média |
| **Baseado em JavaScript** | Injetado em páginas web (web skimming) | Média |

### Como capturam e exfiltram (conceitual)

De forma geral, um keylogger de software:

1. **Intercepta os eventos de teclado** — se registrando junto ao sistema operacional para ser notificado a cada tecla (o chamado *hooking*);
2. **Armazena** o que foi digitado em um buffer/arquivo local, muitas vezes junto com contexto (janela/aplicativo ativo);
3. **Exfiltra** periodicamente os dados para o atacante — por e-mail, upload para um servidor, ou um canal de C2 (*command and control*);
4. Busca **persistência** para sobreviver a reinicializações (chaves de registro de inicialização, pasta Startup, tarefas agendadas).

> ⚠️ Este repositório **não** inclui código que faça essa captura — descrevê-la em nível conceitual já cumpre o objetivo de entender o funcionamento. O valor está em saber **detectar e bloquear**.

### 🔎 Como detectar

- **Processos desconhecidos** rodando em segundo plano (Gerenciador de Tarefas, `tasklist`, Process Explorer);
- **Conexões de rede suspeitas** saindo da máquina (exfiltração) — monitorar com `netstat`, firewall, IDS;
- **Mecanismos de persistência** incomuns (chaves Run do registro, pasta de Inicialização, tarefas agendadas);
- **Antivírus/anti-spyware atualizado** e EDR comportamental;
- Comportamento estranho: lentidão, atraso ao digitar, arquivos de log crescendo em pastas temporárias.

### 🛡️ Como mitigar e se proteger

- **Antimalware atualizado** + varreduras regulares;
- **MFA (autenticação multifator):** mesmo que a senha seja capturada, o segundo fator barra o acesso;
- **Gerenciador de senhas:** o preenchimento automático não "digita" a senha, reduzindo a captura por keyloggers simples;
- **Teclado virtual** para dados críticos (defesa parcial);
- **Mantenha SO e navegador atualizados** (fecha vulnerabilidades de injeção);
- **Cuidado com downloads e anexos** — o vetor nº 1;
- **Inspeção física** das portas USB em ambientes sensíveis (contra keyloggers de hardware);
- **Princípio do menor privilégio** — dificulta a instalação e a persistência.

---

## 🧪 Laboratório defensivo (scripts)

Em vez de implementar as ameaças, este projeto traz **ferramentas de defesa** em Python, na pasta [`/scripts`](./scripts). Elas ajudam a **detectar** os sinais descritos acima, em uma máquina própria ou de laboratório:

| Script | O que faz | Ameaça relacionada |
|---|---|---|
| [`detector_canary.py`](./scripts/detector_canary.py) | Cria arquivos-isca e monitora se eles são modificados (sinal de criptografia em massa) | Ransomware |
| [`monitor_arquivos.py`](./scripts/monitor_arquivos.py) | Detecta criação/renomeação anormal de arquivos em uma pasta num curto intervalo | Ransomware |
| [`checa_persistencia.py`](./scripts/checa_persistencia.py) | Lista (somente leitura) locais comuns de persistência no Windows para inspeção | Keylogger / malware geral |

> Os scripts são **read-only / defensivos** — eles observam e alertam, nunca atacam. Veja os comentários dentro de cada arquivo para uso.

---

## ✅ Boas práticas gerais de proteção

Resumo das defesas que valem para **qualquer** malware:

1. **Backup 3-2-1** testado e com cópia offline;
2. **Atualizações** de SO e aplicativos em dia (patching);
3. **MFA** em todas as contas importantes;
4. **Princípio do menor privilégio** (não use admin no dia a dia);
5. **EDR / antivírus** com detecção comportamental;
6. **Conscientização contra phishing** — o fator humano é o elo mais explorado;
7. **Segmentação de rede** e firewall;
8. **Plano de resposta a incidentes** pronto antes de precisar dele.

---

## 🎓 Reflexões e Aprendizados

Durante este estudo foi possível perceber que:

- **A defesa vale mais que o ataque:** entender como o ransomware cifra ou como o keylogger captura só tem valor prático quando vira capacidade de **detectar e prevenir**;
- **O backup é a única defesa que realmente derrota o ransomware** — sem ele, a vítima fica refém; com ele, o ataque vira um transtorno recuperável;
- **O MFA neutraliza grande parte do dano de um keylogger**, porque a senha sozinha deixa de ser suficiente;
- **O elo mais fraco é humano:** a maioria das infecções começa em um clique (phishing). Tecnologia ajuda, mas conscientização é essencial;
- Documentar a ameaça de forma defensiva constrói um portfólio que mostra **maturidade em segurança** — o que o mercado realmente procura.

> 🔑 **Reflexão final:** o profissional de segurança estuda o malware não para reproduzi-lo, mas para **antecipá-lo**. Conhecer o adversário é o primeiro passo para proteger pessoas e organizações.

---

## 📚 Referências

- [MITRE ATT&CK — Data Encrypted for Impact (T1486)](https://attack.mitre.org/techniques/T1486/)
- [MITRE ATT&CK — Input Capture: Keylogging (T1056/001)](https://attack.mitre.org/techniques/T1056/001/)
- [CISA — StopRansomware](https://www.cisa.gov/stopransomware)
- [CISA — #StopRansomware Guide (boas práticas)](https://www.cisa.gov/resources-tools/resources/stopransomware-guide)
- [NIST — Ransomware Risk Management (NISTIR 8374)](https://csrc.nist.gov/pubs/ir/8374/final)
- [OWASP — Phishing / Credential Theft](https://owasp.org/)
- [Cartilha de Segurança (CERT.br)](https://cartilha.cert.br/)
- [DIO — Digital Innovation One](https://www.dio.me/)

---

<div align="center">

Desenvolvido como parte da formação em **Cybersegurança** da **DIO** 🚀

*Estudo defensivo, com fins exclusivamente educacionais.*

</div>
