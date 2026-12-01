# Changelog

Mudanças relevantes para quem opera ou mantém o Mapa de Estoque, da mais recente para a mais
antiga. O detalhe de cada uma está no histórico do git.

## 2026-12-01

- Relatório que volta do Geweb só com o cabeçalho, sem nenhum produto, passa a ser "sem
  dados": não é enviado ao fornecedor, o alerta da rodada o nomeia e o mensal fica dado como
  entregue. Antes, a formatação recusava e o bruto vazio era enviado no lugar — aconteceu
  com a MEDQUIMICA em 30/11 e 01/12.
- A MEDQUIMICA (47658) foi desativada, e a TORRENT segue só com o 54843 (Extrema): o 21411
  (Barueri) sumiu da lista do Geweb entre 23 e 30/11. Não vamos mais trabalhar com esses dois
  códigos. São 47 laboratórios ativos; a segunda passa a 46 semanais, e o pior caso (mensal
  atrasado recuperado numa segunda) a 93, dentro da cota de 95.

## 2026-10-26

- A tarefa agendada roda sem janela, pelo novo `executar-oculto.vbs`. Na primeira rodada real,
  a janela do cmd foi fechada no meio da extração e nada foi enviado; os 47 mapas da semana
  saíram à mão no mesmo dia.
- O relatório da revisão semanal conta o desfecho de cada laboratório, e não cada tentativa:
  uma falha que deu certo numa nova tentativa sai em "Falhas resolvidas na semana", e não
  como pendência. A planilha anexa continua trazendo cada tentativa.

## 2026-10-23

- **Envio real às indústrias a partir de 26/10/2026**, pela tarefa agendada às 08:30 nos dias
  úteis. A cópia do cadastro passa a ser só o comprador de cada laboratório; a resposta da
  indústria continua indo ao comprador pelo `Reply-To`.
- Novas variáveis `COPIA_TEMPORARIA` e `COPIA_TEMPORARIA_ATE`: substituem a cópia do cadastro
  até a data, inclusive. O primeiro envio real (26/10) sai só com pedro@ em cópia; a partir de
  27/10 volta a valer a do cadastro.
- A revisão semanal foi religada, com a tarefa `Mapa de Estoque - Leitura`.

- Entraram as duas LUXBIOTECH da `ENVIO MAPA.xlsx`, semanal de segunda e mensal:
  LUXBIOTECH (61596, carteira do Yuri, para roberto.mattos@ems.com.br) e
  LUXBIOTECH_EMS_HPC (44421, 58532 e 47228 num relatório só, carteira da Joici, para
  claudio.mendonca@legrandpharma.com.br). A EMS_OTC saiu: os códigos dela passaram para a
  LUXBIOTECH_EMS_HPC. Nenhuma das duas recebe o mensal de setembro.
- São 48 laboratórios ativos; a segunda passa a 47 semanais, e o pior caso (mensal atrasado
  recuperado numa segunda) a 95. A cota por hora (`MAX_ENVIOS_POR_HORA`) passou de 93 para
  95. Com os 2 e-mails da revisão são 97 dos 100 por hora que a Locaweb aceita na caixa.

## 2026-10-19

- Entrou a EMS_OTC (códigos 47228 e 58532, num relatório só), na carteira da Joici: semanal
  de segunda e mensal, para tainah.souza@grupoems.com. São 47 laboratórios ativos; a segunda
  passa a 46 semanais, e o pior caso (mensal atrasado recuperado numa segunda) a 93.
- A cota por hora (`MAX_ENVIOS_POR_HORA`) passou de 92 para 93, para caber esse pior caso.
  Com os 2 e-mails da revisão são 95 dos 100 por hora que a Locaweb aceita na caixa.

## 2026-10-01

- BAYER_OTC, EUROFARMA_OTC e NOVA_QUIMICA passaram a receber também o mensal: são 46
  mensais no 1º dia útil, a partir do de setembro de 2026. O pior caso (mensal atrasado
  recuperado numa segunda) sobe para 91 mensagens.
- A cota por hora (`MAX_ENVIOS_POR_HORA`) passou de 90 para 92, para caber esse pior caso.
  Com os 2 e-mails da revisão são 93 dos 100 por hora que a Locaweb aceita na caixa.

## 2026-09-30

- **Revisão semanal.** Com `REVISAO_PARA` no `.env`, a rodada de segunda manda à revisora o
  resumo da semana, com a planilha da semana anexa, e uma tarefa de hora em hora confere na
  caixa dela, só lendo, se o e-mail foi aberto. A planilha de histórico ganhou a aba
  `Revisoes`; sem leitura em `REVISAO_PRAZO_DIAS` dias úteis, a gerente é avisada. Nova
  tarefa agendada: `Mapa de Estoque - Leitura` (veja `docs/agendamento.md`).

## 2026-09-29

- O MEDLEY_GENERICOS (códigos 112481 e 112489) passou do semanal de segunda para o de quarta.
  A segunda cai para 45 semanais, e o pior caso (mensal atrasado recuperado numa segunda)
  para 88 mensagens.
- Proposta de revisão semanal: a leitura do relatório passa a ser conferida pela marcação de
  lida na caixa da revisora, por IMAP, no lugar do recibo de leitura. Mecanismo testado;
  ainda não implementado.

## 2026-09-25

- Documentação reorganizada: o README virou uma visão geral, e os guias foram para `docs/`
  (instalação, configuração, operação, envio, agendamento, solução de problemas e
  desenvolvimento). Inclui o roteiro de migração para outra máquina ou servidor.
- O estado da automação (`estado.json`, `envios.json`, `sequencia.json`,
  `ultima-rodada.json`) passou da raiz do projeto para `dados/`. A primeira rodada move os
  arquivos sozinha.
- `docs/` organizada com índice, a pasta `referencia/` e a proposta de revisão semanal.

## 2026-09-17

- Histórico das rodadas em planilha: uma por mês, dentro do `FORMATADO_DIR`, com as abas
  `Envios`, `Extracoes` e `Rodadas`, registrando também o que falhou e o motivo.
- `--comprador` filtra a extração e o envio pela carteira de um ou mais compradores.

## 2026-09-16

- **Quatro compradores.** A planilha `ENVIO MAPA.xlsx` passou a trazer a coluna `COMPRADOR`
  preenchida. Todo laboratório ganhou um bloco `comprador` (nome, cargo, telefones e
  `responder_para`), e cada comprador entra na `copia` da própria carteira.
- Entraram 22 laboratórios: são 46 ativos. Saiu a PRINCIPIA, a pedido da compradora, e a
  quinta-feira voltou a ser um dia sem envio.
- A saída ganhou um nível: `COMPRADOR\LABORATORIO\AAAA-MM\arquivo.xlsx`.
- Teto por rodada ajustado para 95 mensagens, para caber o pior caso legítimo (mensal
  atrasado recuperado numa segunda-feira).
- Cadastro novo a partir de `ENVIO MAPA.xlsx`: todos os laboratórios passam a receber o
  semanal de segunda (EUROFARMA_RX e MARJAN também na quarta), entra a CELLERA e sai a ASPEN
  (`ativo: false`).

## 2026-09-15

- Só o `.xlsx` formatado fica guardado, numa pasta por mês. O bruto do Geweb é apagado,
  exceto quando a formatação falha.

## 2026-08-28

- Primeira versão em produção: extração do Geweb, formatação em `.xlsx`, agenda mensal e
  semanal com recuperação do mensal perdido, e envio por e-mail (SMTP) e WhatsApp (API).
- Testes automatizados do calendário, da agenda e da validação do cadastro.
- Um cadastro inválido tira só aquele laboratório da rodada, em vez de derrubá-la inteira.
- Log unificado, com rotação.
- E-mail de alerta quando a rodada não termina limpa.
- Tarefa agendada criada, desabilitada até o fim da homologação.

## 2026-08-27

- Assinatura oficial da Sogamax no e-mail, em HTML com imagens embutidas.
- SANOFI_MEDLEY desligada (`ativo: false`), por fim da parceria.

## 2026-08-26

- Contatos das indústrias cadastrados a partir da coluna `E-MAIL` da planilha do comprador:
  24 laboratórios, canal e-mail.
