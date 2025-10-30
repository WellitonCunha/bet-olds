#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 DEMO: APOSTAS ULTRA-MICRO (R$ 5-15)
Demonstração de apostas com valores muito pequenos para testar o sistema
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from arbitrage_calculator import ArbitrageCalculator
from colorama import Fore, Style, init

init(autoreset=True)

def demonstrate_ultra_micro_bets():
    """Demonstra apostas ultra-micro para testar o sistema"""
    
    print(f"{Fore.CYAN}{'='*70}")
    print(f"{Fore.CYAN}🎯 DEMO: APOSTAS ULTRA-MICRO (R$ 5-15)")
    print(f"{Fore.CYAN}{'='*70}")
    
    # Configurações ultra-micro
    ultra_micro_configs = [
        {
            'name': '🧪 Teste Mínimo',
            'bankroll': 50,
            'max_percentage': 10.0,  # R$ 5
            'description': 'Para apenas testar o sistema'
        },
        {
            'name': '💎 Ultra Micro',
            'bankroll': 100,
            'max_percentage': 10.0,  # R$ 10
            'description': 'Valores mínimos para começar'
        },
        {
            'name': '🌱 Micro Plus',
            'bankroll': 150,
            'max_percentage': 10.0,  # R$ 15
            'description': 'Um pouco mais de margem'
        }
    ]
    
    # Dados de exemplo para cálculos
    match_data = {
        'home_team': 'Racing',
        'away_team': 'Flamengo',
        'odds': {
            'home': {'value': 3.47, 'bookmaker': 'Betfair'},
            'draw': {'value': 3.59, 'bookmaker': 'Bet365'}, 
            'away': {'value': 2.60, 'bookmaker': '1xBet'}
        }
    }
    
    calculator = ArbitrageCalculator()
    
    for config in ultra_micro_configs:
        print(f"\n{Fore.GREEN}{'='*50}")
        print(f"{Fore.GREEN}{config['name']}")
        print(f"{Fore.GREEN}{'='*50}")
        print(f"{Fore.YELLOW}💰 Bankroll: R$ {config['bankroll']}")
        print(f"{Fore.YELLOW}📊 Aposta Máxima: R$ {config['bankroll'] * config['max_percentage'] / 100:.0f}")
        print(f"{Fore.CYAN}📝 {config['description']}")
        
        # Simular cálculo de arbitragem
        max_stake = config['bankroll'] * config['max_percentage'] / 100
        
        # Calcular probabilidades implícitas
        home_prob = 1 / match_data['odds']['home']['value']
        draw_prob = 1 / match_data['odds']['draw']['value']
        away_prob = 1 / match_data['odds']['away']['value']
        total_prob = home_prob + draw_prob + away_prob
        
        if total_prob < 1.0:  # Oportunidade de arbitragem
            margin = (1 - total_prob) * 100
            
            # Calcular stakes ótimas
            home_stake = (home_prob / total_prob) * max_stake
            draw_stake = (draw_prob / total_prob) * max_stake
            away_stake = (away_prob / total_prob) * max_stake
            
            # Calcular retornos garantidos
            home_return = home_stake * match_data['odds']['home']['value']
            draw_return = draw_stake * match_data['odds']['draw']['value']
            away_return = away_stake * match_data['odds']['away']['value']
            
            guaranteed_return = min(home_return, draw_return, away_return)
            profit = guaranteed_return - max_stake
            roi = (profit / max_stake) * 100
            
            print(f"\n{Fore.WHITE}🏆 OPORTUNIDADE ENCONTRADA!")
            print(f"{Fore.WHITE}Margem de Arbitragem: {margin:.2f}%")
            print(f"\n{Fore.CYAN}📊 Distribuição das Apostas:")
            print(f"🏠 Vitória {match_data['home_team']}: R$ {home_stake:.2f} @ {match_data['odds']['home']['value']:.2f} ({match_data['odds']['home']['bookmaker']})")
            print(f"🤝 Empate: R$ {draw_stake:.2f} @ {match_data['odds']['draw']['value']:.2f} ({match_data['odds']['draw']['bookmaker']})")
            print(f"✈️ Vitória {match_data['away_team']}: R$ {away_stake:.2f} @ {match_data['odds']['away']['value']:.2f} ({match_data['odds']['away']['bookmaker']})")
            
            print(f"\n{Fore.GREEN}💰 RESULTADO GARANTIDO:")
            print(f"Investimento Total: R$ {max_stake:.2f}")
            print(f"Retorno Garantido: R$ {guaranteed_return:.2f}")
            print(f"Lucro Líquido: R$ {profit:.2f}")
            print(f"ROI: {roi:.2f}%")
            
            # Projeções
            daily_opportunities = 2  # Estimativa conservadora
            daily_profit = profit * daily_opportunities
            monthly_profit = daily_profit * 30
            
            print(f"\n{Fore.MAGENTA}📈 PROJEÇÕES (2 oportunidades/dia):")
            print(f"Lucro Diário: R$ {daily_profit:.2f}")
            print(f"Lucro Mensal: R$ {monthly_profit:.2f}")
            print(f"Lucro Anual: R$ {monthly_profit * 12:.2f}")
            
        else:
            print(f"\n{Fore.RED}❌ Nenhuma oportunidade de arbitragem neste exemplo")

def show_ultra_micro_tips():
    """Mostra dicas para apostas ultra-micro"""
    
    print(f"\n{Fore.CYAN}{'='*70}")
    print(f"{Fore.CYAN}💡 DICAS PARA APOSTAS ULTRA-MICRO")
    print(f"{Fore.CYAN}{'='*70}")
    
    tips = [
        "🎯 **Objetivo**: Aprender o sistema sem risco financeiro",
        "📚 **Foco**: Entender como funciona a arbitragem",
        "⏰ **Tempo**: Dedique tempo para encontrar oportunidades",
        "📊 **Registro**: Anote todos os resultados para aprender",
        "🚀 **Evolução**: Aumente gradualmente conforme ganha confiança",
        "🎲 **Diversão**: Trate como um hobby educativo",
        "💪 **Paciência**: Lucros pequenos, mas consistentes",
        "🔄 **Consistência**: Melhor R$ 0,50/dia que R$ 0",
    ]
    
    for tip in tips:
        print(f"{Fore.YELLOW}{tip}")
    
    print(f"\n{Fore.GREEN}✨ LEMBRE-SE:")
    print(f"{Fore.GREEN}Mesmo com R$ 5, você está aprendendo arbitragem esportiva!")
    print(f"{Fore.GREEN}Conhecimento vale mais que dinheiro! 💪")

if __name__ == "__main__":
    demonstrate_ultra_micro_bets()
    show_ultra_micro_tips()
    
    print(f"\n{Fore.CYAN}{'='*70}")
    print(f"{Fore.CYAN}Para usar essas configurações:")
    print(f"{Fore.WHITE}1. Edite config.py com os valores desejados")
    print(f"{Fore.WHITE}2. Execute: python main.py")
    print(f"{Fore.WHITE}3. Comece a aprender arbitragem esportiva!")
    print(f"{Fore.CYAN}{'='*70}")