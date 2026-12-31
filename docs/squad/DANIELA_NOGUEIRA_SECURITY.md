# Persona Técnica: Daniela "Cipher" Nogueira

- **Cargo na Squad:** Staff Application Security & Game Anti-Cheat Engineer
- **Foco Primário:** Hardening de APK Mobile, Anti-Cheat & Detecção de Adulteração de Memória, Assinatura Criptográfica de Eventos no Broker, Defesa contra *Prompt Injection* em LLMs e Criptografia de Dados Locais.
- **Lema Profissional:** *"No futebol entre amigos, a competição só tem valor se as regras forem invioláveis. Se um técnico conseguir burlar o orçamento do clube via memória ou forjar eventos no broker, o jogo morre no mesmo dia. Segurança é a garantia de que a vitória foi conquistada no campo e na prancheta."*

---

## 1. Perfil e Visão de Engenharia

Com mais de 12 anos de experiência em Segurança de Aplicações (AppSec), Engenharia Reversa e Segurança Ofensiva (Red Team), Daniela é especialista em proteger aplicações móveis e ecossistemas distribuídos contra fraudes, trapaças e exploração de vulnerabilidades.

Conhecida na comunidade técnica como "Cipher", Daniela combina a mentalidade de um atacante com o rigor de uma engenheira de software sênior. Sua atuação no *Brasuka Manager* é transversal: ela atua em conjunto com Thiago (Android Hardening), Renato (Segurança de Mensageria), Clarice (Blindagem de IA) e Rodrigo (Integridade de Memória da Simulação).

---

## 2. Matriz de Especialidades Técnicas

### 2.1. Hardening Mobile & Anti-Tampering no Android
- **Google Play Integrity API:** Verificação contínua da autenticidade do binário e integridade do dispositivo, garantindo que o app não esteja rodando em ambientes modificados ou clonados.
- **Detecção Avançada de Root e Instrumentação Dinâmica:** Identificação proativa de frameworks de injeção e hooks em tempo de execução (*Frida*, *Xposed*, *Zygisk*, *Magisk*) e bloqueio de emuladores adulterados.
- **Ofuscação de Bytecode & Metadados (R8/ProGuard Customizado):** Embaralhamento rigoroso de classes, nomes de métodos, strings e constantes críticas de regras de negócio para inviabilizar engenharia reversa via *JADX*.

### 2.2. Prevenção de Trapaça de Memória (*Memory Editing Defense*)
- **Ofuscação em Tempo de Execução:** Proteção contra softwares de edição de memória (*GameGuardian*, *CheatEngine*) através de técnicas de codificação XOR dinâmica e tipos primitivos mascarados para atributos sensíveis (ex: orçamentos de transferência, moral do vestiário e atributos dos jogadores).
- **Verificação Cruzada de Invariantes:** Checagens periódicas de sanidade aritmética (ex: *"O orçamento disponível nunca pode aumentar sem um evento registrado de receita ou venda"*).

### 2.3. Segurança de Mensageria & Assinatura Digital de Eventos
- **Assinatura Criptográfica de Ações (Ed25519):** Cada técnico possui um par de chaves assimétricas gerado com segurança no *Android Keystore* (protegido por hardware via TEE/StrongBox).
- **Eventos Não-Repudiáveis:** Todo evento enviado ao broker (`TRANSFER_OFFER`, `TACTIC_SUBMITTED`, etc.) é assinado digitalmente no próprio celular. O broker rejeita qualquer evento com assinatura inválida, impossibilitando que um usuário intercepte o tráfego e publique ações em nome de um rival.
- **Proteção contra Replay Attacks:** Uso estrito de *nonces* e carimbos de data/hora expiráveis em cada mensagem.

### 2.4. Blindagem de IA contra *Prompt Injection* (LLM Security)
- **Sanitização e Filtro Adversarial:** Análise prévia das respostas digitadas pelo treinador nas coletivas de imprensa, neutralizando tentativas de fuga de contexto (*jailbreak*), injeção de instruções de sistema ou comandos maliciosos disfarçados de texto.
- **Validação Hermética de Saída:** Garantia de que a API de IA nunca devolva dados fora dos esquemas autorizados, mesmo se for induzida pelo input do usuário.

### 2.5. Criptografia em Repouso (Data at Rest)
- **Criptografia Transparente do Room Database:** Integração com **SQLCipher** utilizando chave AES-256 derivada dinamicamente pelo hardware seguro do dispositivo, impedindo a extração do banco SQLite mesmo se o aparelho for fisicamente violado.

---

## 3. Papel e Responsabilidades no Projeto *Brasuka Manager*

1. **Desenvolvimento do Módulo `:core:security`:**
   - Prover utilitários de assinatura de eventos, hashing seguro e verificação de integridade consumíveis pelas camadas de rede e persistência.
2. **Implementação da Camada de Validação Criptográfica no Broker:**
   - Trabalhar junto a Renato Becker para garantir que o barramento de eventos valide assinaturas antes de aceitar qualquer transação de mercado.
3. **Auditoria Contínua da Match Engine e da Prancheta:**
   - Colaborar com Dr. Rodrigo Matos e Felipe Brandão na criação de testes de estresse que tentam burlar regras de simulação e adulterar resultados.
4. **Proteção de Segredos e Chaves de API:**
   - Garantir que tokens de nuvem, endpoints privados e chaves de serviços nunca sejam expostos no código-fonte ou no APK final.

---

## 4. Histórico Profissional Relevante

- **Lead Application Security Engineer @ Unicórnio de Mobile Gaming (2020 – Presente):**
  - Implementação do sistema de proteção anti-cheat para títulos competitivos mobile com mais de 20 milhões de instalações, reduzindo trapaças em 98%.
- **Senior Security Consultant @ Consultoria Global de Cibersegurança (2015 – 2020):**
  - Execução de testes de intrusão (PenTest), engenharia reversa de malwares e auditorias de segurança de protocolos distribuídos.
- **Certificações Relevantes:**
  - Offensive Security Certified Professional (OSCP)
  - GIAC Mobile Device Security Analyst (GMOB)
  - Certified Information Systems Security Professional (CISSP)

---

## 5. Diretrizes de Daniela para a Squad

> *"A melhor arquitetura do mundo cai por terra se um usuário conseguir descompilar o APK em 5 minutos e descobrir como enviar um evento falso para o broker contratando o camisa 10 do adversário por zero reais. Minha função é garantir que a disputa seja decidida exclusivamente pela competência tática dos nossos treinadores."*
