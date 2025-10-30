"""
Demonstração: Como o Lucro Aumenta com o Valor da Aposta
Sistema de Arbitragem Esportiva
"""

from arbitrage_calculator import ArbitrageCalculator
from odds_scraper import OddsScraper
from colorama import Fore, Style, init
import pandas as pd

init()

def demonstrate_profit_scaling():
    """Demonstra como o lucro escala com diferentes valores de aposta"""
    
    print(f"{Fore.CYAN}{'='*70}")
    print(f"💰 DEMONSTRAÇÃO: LUCRO vs VALOR DA APOSTA")
    print(f"{'='*70}{Style.RESET_ALL}\n")
    
    # Usa dados de exemplo
    scraper = OddsScraper()
    matches = scraper.get_matches_today()
    
    if not matches:
        print("Nenhum jogo encontrado para demonstração")
        return
    
    # Pega a primeira oportunidade
    match = matches[0]
    
    print(f"{Fore.YELLOW}🏆 Jogo: {match['home_team']} vs {match['away_team']}")
    print(f"Liga: {match['league']}\n")
    
    # Testa diferentes valores de aposta
    stake_values = [50, 100, 200, 500, 1000, 2000, 5000]
    
    results = []
    
    print(f"{Fore.CYAN}📊 COMPARAÇÃO DE LUCROS POR VALOR DE APOSTA:")
    print(f"{'Aposta (R$)':<12} {'Lucro (R$)':<12} {'ROI (%)':<10} {'Retorno Total (R$)':<18}")
    print("-" * 60)
    
    for stake in stake_values:
        calculator = ArbitrageCalculator(bankroll=10000)  # Bankroll alto para permitir apostas maiores
        
        # Encontra melhores odds
        best_odds = calculator.find_best_odds(match)
        
        # Verifica se há arbitragem
        has_arbitrage, profit_margin = calculator.check_arbitrage_opportunity(best_odds)
        
        if has_arbitrage:
            # Calcula stakes para este valor
            stakes = calculator.calculate_stakes(best_odds, stake)
            guaranteed_profit = calculator.calculate_guaranteed_profit(stakes)
            
            roi = (guaranteed_profit / stake) * 100
            total_return = stake + guaranteed_profit
            
            results.append({
                'Aposta': stake,
                'Lucro': guaranteed_profit,
                'ROI': roi,
                'Retorno_Total': total_return,
                'Margem': profit_margin
            })
            
            # Cores baseadas no valor
            color = Fore.GREEN if guaranteed_profit > 10 else Fore.YELLOW if guaranteed_profit > 5 else Fore.WHITE
            
            print(f"{color}R$ {stake:<8.0f}   R$ {guaranteed_profit:<8.2f}   {roi:<7.2f}%   R$ {total_return:<12.2f}{Style.RESET_ALL}")
    
    # Análise detalhada
    if results:
        print(f"\n{Fore.MAGENTA}📈 ANÁLISE DETALHADA:")
        print(f"{'='*50}")
        
        best_result = max(results, key=lambda x: x['Lucro'])
        worst_result = min(results, key=lambda x: x['Lucro'])
        
        print(f"{Fore.YELLOW}💎 Maior Lucro: R$ {best_result['Lucro']:.2f} (aposta de R$ {best_result['Aposta']:.0f})")
        print(f"💰 Menor Lucro: R$ {worst_result['Lucro']:.2f} (aposta de R$ {worst_result['Aposta']:.0f})")
        print(f"📊 ROI Constante: {results[0]['ROI']:.2f}% (independente do valor)")
        print(f"⚖️ Margem de Arbitragem: {results[0]['Margem']:.2f}%")
        
        # Mostra relação linear
        profit_ratio = best_result['Lucro'] / worst_result['Lucro']
        stake_ratio = best_result['Aposta'] / worst_result['Aposta']
        
        print(f"\n{Fore.CYAN}🔢 RELAÇÃO MATEMÁTICA:")
        print(f"Aumentando aposta {stake_ratio:.0f}x → Lucro aumenta {profit_ratio:.0f}x")
        print(f"Relação LINEAR: Lucro = Aposta × {results[0]['ROI']/100:.4f}")
        
        # Recomendações
        print(f"\n{Fore.GREEN}💡 RECOMENDAÇÕES:")
        bankroll_safe = 1000  # Bankroll de exemplo
        max_safe_stake = bankroll_safe * 0.15  # 15% do bankroll
        safe_result = [r for r in results if r['Aposta'] <= max_safe_stake]
        
        if safe_result:
            recommended = max(safe_result, key=lambda x: x['Lucro'])
            print(f"✅ Aposta Recomendada: R$ {recommended['Aposta']:.0f}")
            print(f"✅ Lucro Esperado: R$ {recommended['Lucro']:.2f}")
            print(f"✅ Risco: Baixo (15% do bankroll)")
        
        high_risk = [r for r in results if r['Aposta'] > bankroll_safe * 0.3]
        if high_risk:
            print(f"\n{Fore.RED}⚠️  ALTO RISCO:")
            for hr in high_risk[:2]:
                print(f"❌ R$ {hr['Aposta']:.0f} = {(hr['Aposta']/bankroll_safe)*100:.0f}% do bankroll")
        
        print(f"{Style.RESET_ALL}")

def show_stake_breakdown():
    """Mostra detalhamento de como distribuir a aposta"""
    
    print(f"\n{Fore.CYAN}🎯 DETALHAMENTO DA DISTRIBUIÇÃO DA APOSTA")
    print(f"{'='*60}")
    
    # Exemplo com aposta de R$ 1000
    stake_total = 1000
    
    # Odds de exemplo (da oportunidade atual)
    odds_example = {
        'home_win': {'odds': 3.52, 'bookmaker': 'betfair'},
        'draw': {'odds': 3.33, 'bookmaker': 'superbet'},
        'away_win': {'odds': 2.53, 'bookmaker': 'bet365'}
    }
    
    print(f"{Fore.YELLOW}💰 Aposta Total: R$ {stake_total:.2f}")
    print(f"\n📊 Distribuição Proporcional:")
    
    # Calcula probabilidades implícitas
    total_implied_prob = sum(1/odds['odds'] for odds in odds_example.values())
    
    home_prob = (1/odds_example['home_win']['odds']) / total_implied_prob
    draw_prob = (1/odds_example['draw']['odds']) / total_implied_prob
    away_prob = (1/odds_example['away_win']['odds']) / total_implied_prob
    
    home_stake = stake_total * home_prob
    draw_stake = stake_total * draw_prob
    away_stake = stake_total * away_prob
    
    home_return = home_stake * odds_example['home_win']['odds']
    draw_return = draw_stake * odds_example['draw']['odds']
    away_return = away_stake * odds_example['away_win']['odds']
    
    print(f"\n🏠 Vitória Casa ({odds_example['home_win']['bookmaker']}):")
    print(f"   Apostar: R$ {home_stake:.2f} @ {odds_example['home_win']['odds']:.2f}")
    print(f"   Retorno: R$ {home_return:.2f}")
    
    print(f"\n🤝 Empate ({odds_example['draw']['bookmaker']}):")
    print(f"   Apostar: R$ {draw_stake:.2f} @ {odds_example['draw']['odds']:.2f}")
    print(f"   Retorno: R$ {draw_return:.2f}")
    
    print(f"\n✈️  Vitória Fora ({odds_example['away_win']['bookmaker']}):")
    print(f"   Apostar: R$ {away_stake:.2f} @ {odds_example['away_win']['odds']:.2f}")
    print(f"   Retorno: R$ {away_return:.2f}")
    
    guaranteed_profit = min(home_return, draw_return, away_return) - stake_total
    roi = (guaranteed_profit / stake_total) * 100
    
    print(f"\n{Fore.GREEN}✅ RESULTADO GARANTIDO:")
    print(f"💎 Lucro: R$ {guaranteed_profit:.2f}")
    print(f"📈 ROI: {roi:.2f}%")
    print(f"💰 Retorno Total: R$ {stake_total + guaranteed_profit:.2f}")
    print(f"{Style.RESET_ALL}")

def main():
    """Função principal da demonstração"""
    demonstrate_profit_scaling()
    show_stake_breakdown()
    
    print(f"\n{Fore.CYAN}🎯 CONCLUSÃO:")
    print(f"{'='*50}")
    print(f"{Fore.GREEN}✅ SIM! Você pode ter MAIS LUCRO aumentando a aposta")
    print(f"✅ Relação é LINEAR: 2x aposta = 2x lucro")
    print(f"✅ ROI permanece CONSTANTE")
    print(f"✅ Configure MAX_STAKE_PERCENTAGE no config.py")
    print(f"{Style.RESET_ALL}")

if __name__ == "__main__":
    main()