# Perfis de Configuração para Diferentes Níveis de Aposta
# Escolha o perfil que se adequa ao seu capital e apetite de risco

# =============================================================================
# PERFIL INICIANTE - Apostas pequenas para aprender
# =============================================================================
PERFIL_INICIANTE = {
    'BANKROLL': 500,
    'MAX_STAKE_PERCENTAGE': 10.0,  # Máximo R$ 50 por aposta
    'MIN_PROFIT_PERCENTAGE': 1.0,
    'DESCRICAO': 'Ideal para quem está começando - baixo risco'
}

# =============================================================================  
# PERFIL CONSERVADOR - Apostas moderadas com segurança
# =============================================================================
PERFIL_CONSERVADOR = {
    'BANKROLL': 2000,
    'MAX_STAKE_PERCENTAGE': 10.0,  # Máximo R$ 200 por aposta
    'MIN_PROFIT_PERCENTAGE': 1.5,
    'DESCRICAO': 'Equilibrio entre segurança e retorno'
}

# =============================================================================
# PERFIL MODERADO - Apostas médias para crescimento
# =============================================================================
PERFIL_MODERADO = {
    'BANKROLL': 5000,
    'MAX_STAKE_PERCENTAGE': 15.0,  # Máximo R$ 750 por aposta
    'MIN_PROFIT_PERCENTAGE': 1.0,
    'DESCRICAO': 'Crescimento consistente com risco controlado'
}

# =============================================================================
# PERFIL AGRESSIVO - Apostas altas para máximo retorno
# =============================================================================
PERFIL_AGRESSIVO = {
    'BANKROLL': 10000,
    'MAX_STAKE_PERCENTAGE': 20.0,  # Máximo R$ 2000 por aposta
    'MIN_PROFIT_PERCENTAGE': 0.8,
    'DESCRICAO': 'Maximizar lucros com maior exposição'
}

# =============================================================================
# PERFIL PROFISSIONAL - Capital alto para arbitragem em escala
# =============================================================================
PERFIL_PROFISSIONAL = {
    'BANKROLL': 50000,
    'MAX_STAKE_PERCENTAGE': 15.0,  # Máximo R$ 7500 por aposta
    'MIN_PROFIT_PERCENTAGE': 0.5,
    'DESCRICAO': 'Operação profissional em grande escala'
}

# =============================================================================
# CONFIGURAÇÃO ATIVA - ALTERE AQUI PARA ESCOLHER SEU PERFIL
# =============================================================================

# Descomente a linha do perfil que você quer usar:

# PERFIL_ATIVO = PERFIL_INICIANTE      # Para começar devagar
# PERFIL_ATIVO = PERFIL_CONSERVADOR    # Para equilíbrio
PERFIL_ATIVO = PERFIL_MODERADO         # Para crescimento (PADRÃO)
# PERFIL_ATIVO = PERFIL_AGRESSIVO      # Para máximo retorno
# PERFIL_ATIVO = PERFIL_PROFISSIONAL   # Para operação em escala

# =============================================================================
# APLICAÇÃO DAS CONFIGURAÇÕES
# =============================================================================

BANKROLL = PERFIL_ATIVO['BANKROLL']
MAX_STAKE_PERCENTAGE = PERFIL_ATIVO['MAX_STAKE_PERCENTAGE']
MIN_PROFIT_PERCENTAGE = PERFIL_ATIVO['MIN_PROFIT_PERCENTAGE']

# Cálculos automáticos
APOSTA_MAXIMA = BANKROLL * (MAX_STAKE_PERCENTAGE / 100)
LUCRO_ESPERADO_MIN = APOSTA_MAXIMA * (MIN_PROFIT_PERCENTAGE / 100)
LUCRO_ESPERADO_MAX = APOSTA_MAXIMA * 0.05  # Assumindo 5% como cenário otimista

print(f"""
🎯 PERFIL ATIVO: {PERFIL_ATIVO['DESCRICAO']}
💰 Bankroll: R$ {BANKROLL:,.2f}
📊 Aposta Máxima: R$ {APOSTA_MAXIMA:,.2f} ({MAX_STAKE_PERCENTAGE}% do bankroll)
💎 Lucro Esperado: R$ {LUCRO_ESPERADO_MIN:.2f} - R$ {LUCRO_ESPERADO_MAX:.2f} por oportunidade
""")

# =============================================================================
# EXEMPLOS DE LUCRO POR PERFIL
# =============================================================================

EXEMPLOS_LUCRO = {
    'INICIANTE': {
        'aposta_tipica': 50,
        'lucro_por_dia': '2-5',
        'lucro_por_mes': '60-150'
    },
    'CONSERVADOR': {
        'aposta_tipica': 200,
        'lucro_por_dia': '8-20',
        'lucro_por_mes': '240-600'
    },
    'MODERADO': {
        'aposta_tipica': 750,
        'lucro_por_dia': '20-50',
        'lucro_por_mes': '600-1500'
    },
    'AGRESSIVO': {
        'aposta_tipica': 2000,
        'lucro_por_dia': '50-150',
        'lucro_por_mes': '1500-4500'
    },
    'PROFISSIONAL': {
        'aposta_tipica': 7500,
        'lucro_por_dia': '200-500',
        'lucro_por_mes': '6000-15000'
    }
}

# =============================================================================
# CONFIGURAÇÕES COMPLEMENTARES (mantidas do arquivo original)
# =============================================================================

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