# Configurações do sistema de arbitragem esportiva

# Configurações gerais
# 🧪 CONFIGURAÇÃO ULTRA-MICRO (R$ 5 POR APOSTA)
BANKROLL = 1000   # Valor total disponível para apostas (R$) - ULTRA-MICRO
MIN_PROFIT_PERCENTAGE = 1.0  # Lucro mínimo para considerar a arbitragem (%)
MAX_STAKE_PERCENTAGE = 10.0  # Máximo % do bankroll para apostar por oportunidade (10% = R$ 5)

# Casas de apostas suportadas
BOOKMAKERS = {
    'superbet': {
        'name': 'Superbet',
        'url': 'https://superbet.com',
        'active': True
    },
    'bet365': {
        'name': 'Bet365', 
        'url': 'https://bet365.com',
        'active': True
    },
    'betfair': {
        'name': 'Betfair',
        'url': 'https://betfair.com', 
        'active': True
    },
    'sportingbet': {
        'name': 'Sportingbet',
        'url': 'https://sportingbet.com',
        'active': True
    }
}

# Headers para requisições HTTP (simular navegador)
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15'
]

# Configurações de scraping
REQUEST_DELAY = 2  # Delay entre requisições (segundos)
TIMEOUT = 10  # Timeout para requisições HTTP
MAX_RETRIES = 3  # Máximo de tentativas por requisição

# Esportes e ligas suportadas
SUPPORTED_SPORTS = {
    'futebol': {
        'leagues': ['Brasileirão', 'Premier League', 'La Liga', 'Champions League'],
        'markets': ['1X2', 'Double Chance', 'Over/Under']
    }
}

# Configurações de log
LOG_LEVEL = 'INFO'
LOG_FILE = 'arbitrage.log'