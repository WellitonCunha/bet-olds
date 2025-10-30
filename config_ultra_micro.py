#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 CONFIGURAÇÃO ULTRA-MICRO: R$ 5 POR APOSTA
Arquivo de configuração para começar com apostas muito pequenas
"""

# ===========================================
# 🧪 CONFIGURAÇÃO ULTRA-MICRO (R$ 5)
# ===========================================

# Bankroll total disponível
BANKROLL = 50  # R$ 50 total

# Porcentagem máxima por aposta (10% = R$ 5)
MAX_STAKE_PERCENTAGE = 10.0

# Lucro mínimo para considerar oportunidade (1%)
MIN_PROFIT_PERCENTAGE = 1.0

# Margem mínima de arbitragem (1%)
MIN_ARBITRAGE_MARGIN = 1.0

# ===========================================
# ⚙️ CONFIGURAÇÕES AVANÇADAS
# ===========================================

# Configurações de scraping
SCRAPING_DELAY = 2  # Segundos entre requests
MAX_RETRIES = 3
TIMEOUT = 10

# Configurações de notificação
ENABLE_SOUND_NOTIFICATIONS = True
ENABLE_EMAIL_NOTIFICATIONS = False
ENABLE_TELEGRAM_NOTIFICATIONS = False

# Configurações de log
LOG_LEVEL = "INFO"
LOG_TO_FILE = True
LOG_FILE = "arbitrage_ultra_micro.log"

# ===========================================
# 📊 RESUMO DA CONFIGURAÇÃO ATUAL
# ===========================================
"""
💰 CONFIGURAÇÃO ULTRA-MICRO ATIVA:

🎯 Perfil: Teste/Aprendizado
💰 Bankroll: R$ 50
📊 Aposta por oportunidade: R$ 5
💎 Lucro esperado: R$ 0.20 - 0.50
🔄 Lucro diário (2 oportunidades): R$ 0.40 - 1.00
📈 Lucro mensal estimado: R$ 12 - 30

✅ IDEAL PARA:
- Aprender o sistema
- Testar sem risco
- Entender arbitragem
- Ganhar experiência

🚀 PRÓXIMOS PASSOS:
- Execute: python main.py
- Observe os resultados
- Anote as oportunidades
- Aumente gradualmente
"""

# ===========================================
# 🎚️ PERFIS PRÉ-DEFINIDOS PARA MUDANÇA RÁPIDA
# ===========================================

PERFIS_PREDEFINIDOS = {
    'ultra_micro': {
        'bankroll': 50,
        'max_stake_percentage': 10.0,
        'descricao': 'R$ 5 por aposta - Para testar'
    },
    'micro': {
        'bankroll': 100,
        'max_stake_percentage': 10.0,
        'descricao': 'R$ 10 por aposta - Mínimo'
    },
    'micro_plus': {
        'bankroll': 200,
        'max_stake_percentage': 10.0,
        'descricao': 'R$ 20 por aposta - Confortável'
    },
    'iniciante': {
        'bankroll': 500,
        'max_stake_percentage': 10.0,
        'descricao': 'R$ 50 por aposta - Padrão'
    },
    'basico': {
        'bankroll': 1000,
        'max_stake_percentage': 10.0,
        'descricao': 'R$ 100 por aposta - Ativo'
    }
}

# ===========================================
# 📝 INSTRUÇÕES DE USO
# ===========================================

INSTRUCOES = """
🎯 COMO USAR ESTA CONFIGURAÇÃO:

1. 📄 Este arquivo já está configurado para R$ 5 por aposta
2. 🚀 Execute: python main.py
3. 📊 Observe os resultados e lucros
4. 📈 Se quiser aumentar, edite BANKROLL e MAX_STAKE_PERCENTAGE
5. 💡 Para perfis prontos, copie valores de PERFIS_PREDEFINIDOS

🔄 MUDANÇA RÁPIDA DE PERFIL:
- Ultra Micro (R$ 5): BANKROLL = 50
- Micro (R$ 10): BANKROLL = 100  
- Micro Plus (R$ 20): BANKROLL = 200
- Iniciante (R$ 50): BANKROLL = 500

💰 EXEMPLO DE RESULTADOS ESPERADOS (R$ 5):
- Lucro por oportunidade: R$ 0.20 - 0.50
- 2 oportunidades/dia: R$ 0.40 - 1.00/dia
- Lucro mensal: R$ 12 - 30
- ROI: 4-6% por aposta

✅ VANTAGENS DO ULTRA-MICRO:
- Risco mínimo (só R$ 5)
- Aprendizado prático
- Confiança gradual
- Base sólida para crescer
"""