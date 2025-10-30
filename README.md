# Sistema de Arbitragem Esportiva 🎯

Um sistema automatizado para encontrar oportunidades de arbitragem em apostas esportivas, comparando odds entre diferentes casas de apostas para garantir lucro independentemente do resultado.

## 🚀 Funcionalidades

- **Coleta Automática de Odds**: Monitora várias casas de apostas (Superbet, Bet365, Betfair, etc.)
- **Cálculo de Arbitragem**: Identifica automaticamente oportunidades de lucro garantido
- **Análise de Risco**: Avalia o risco de cada oportunidade encontrada
- **Interface Visual**: Exibe resultados com cores e formatação clara
- **Exportação CSV**: Salva resultados para análise posterior
- **Logging Completo**: Registra todas as operações para auditoria

## 📦 Instalação

1. Clone ou baixe o projeto
2. Execute o sistema:

```bash
python main.py
```

O sistema criará automaticamente um ambiente virtual e instalará as dependências necessárias.

## ⚙️ Configuração

Edite o arquivo `config.py` para ajustar:

- **BANKROLL**: Valor total disponível para apostas (R$)
- **MIN_PROFIT_PERCENTAGE**: Lucro mínimo para considerar arbitragem (%)
- **MAX_STAKE_PERCENTAGE**: Máximo % do bankroll por aposta
- Casas de apostas ativas
- Configurações de scraping

## 🎯 Como Usar

```bash
python main.py
```

O sistema irá:

1. **Coletar jogos** do dia de várias casas de apostas
2. **Comparar odds** entre todas as casas
3. **Identificar oportunidades** de arbitragem
4. **Calcular valores** exatos para apostar
5. **Exibir resultados** com análise de risco
6. **Salvar dados** em CSV para histórico

## 📊 Exemplo de Output

```
🎯 SISTEMA DE ARBITRAGEM ESPORTIVA 🎯
====================================
Bankroll: R$ 1,000.00
Data/Hora: 29/10/2024 14:30:15

🏆 OPORTUNIDADE DE ARBITRAGEM ENCONTRADA!
==========================================
Jogo: Racing vs Flamengo
Liga: Copa Libertadores
Data: 29/10/2024 16:30

📊 ANÁLISE FINANCEIRA:
Margem de Lucro: 2.35%
Lucro Garantido: R$ 23.50
ROI: 2.35%
Stake Total: R$ 100.00

💰 APOSTAS RECOMENDADAS:
Resultado       Casa        Odds    Valor      Retorno
-------------------------------------------------------------
Racing Win      Betfair     3.45    R$ 28.99   R$ 100.00
Empate          Bet365      3.25    R$ 30.77   R$ 100.00
Flamengo Win    Superbet    2.32    R$ 43.10   R$ 100.00

⚠️ AVALIAÇÃO DE RISCO: Baixo
✅ RECOMENDADO
```

## 🔧 Estrutura do Projeto

```
bet/
├── main.py                 # Arquivo principal
├── config.py              # Configurações do sistema
├── odds_scraper.py        # Coleta de odds das casas
├── arbitrage_calculator.py # Cálculos de arbitragem
├── .env.example           # Exemplo de configurações
├── requirements.txt       # Dependências Python
└── README.md             # Este arquivo
```

## 🧮 Como Funciona a Arbitragem

A arbitragem esportiva funciona explorando diferenças nas odds entre casas de apostas:

**Exemplo:**
- **Superbet**: Racing 3.30, Empate 3.15, Flamengo 2.32
- **Bet365**: Racing 3.10, Empate 3.25, Flamengo 2.45
- **Betfair**: Racing 3.45, Empate 3.10, Flamengo 2.25

**Melhor combinação:**
- Racing 3.45 (Betfair)
- Empate 3.25 (Bet365)  
- Flamengo 2.45 (Bet365)

Se a soma das probabilidades implícitas for < 100%, existe arbitragem!

## ⚠️ Avisos Importantes

- **Risco de Conta**: Casas de apostas podem limitar contas que fazem arbitragem
- **Odds Mudam**: As odds podem mudar rapidamente, execute o sistema com frequência
- **Capital**: Mantenha disciplina financeira, não aposte mais que pode perder
- **Legalidade**: Verifique se apostas esportivas são legais em sua jurisdição

## 🔒 Recursos de Segurança

- Headers rotativos para evitar detecção
- Delays entre requisições
- Sistema de retry para falhas de rede
- Logs detalhados para auditoria
- Validação de dados antes dos cálculos

## 📈 Extensões Futuras

- [ ] Integração com APIs oficiais das casas
- [ ] Notificações por Telegram/Email
- [ ] Interface web com Flask/Django
- [ ] Análise histórica de oportunidades
- [ ] Sistema de apostas automático
- [ ] Suporte a mais esportes e mercados

## 🤝 Contribuição

Contribuições são bem-vindas! Areas que precisam de desenvolvimento:

1. **Scrapers específicos** para cada casa de apostas
2. **Melhoria na detecção anti-bot**
3. **Integração com APIs oficiais**
4. **Interface gráfica**
5. **Testes automatizados**

## 📝 Licença

Este projeto é para fins educacionais. Use por sua própria conta e risco.

---

**⚡ Desenvolvido para maximizar oportunidades de arbitragem esportiva de forma automatizada e segura!**