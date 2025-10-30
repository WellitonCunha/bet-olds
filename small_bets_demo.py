"""
Demonstração: Apostas com Valores Menores
Sistema de Arbitragem Esportiva - Configuração para Iniciantes
"""

from arbitrage_calculator import ArbitrageCalculator
from odds_scraper import OddsScraper
from colorama import Fore, Style, init
import pandas as pd

init()

def demonstrate_small_bets():
    """Demonstra apostas com valores menores e mais acessíveis"""
    
    print(f"{Fore.CYAN}{'='*70}")
    print(f"💰 APOSTAS MENORES - CONFIGURAÇÃO PARA INICIANTES")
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
    
    # Testa diferentes valores pequenos de aposta
    small_stake_values = [20, 30, 50, 75, 100, 150, 200]
    
    results = []
    
    print(f"{Fore.CYAN}📊 APOSTAS MENORES - LUCROS ACESSÍVEIS:")
    print(f"{'Aposta (R$)':<12} {'Lucro (R$)':<12} {'ROI (%)':<10} {'Retorno (R$)':<15} {'Perfil':<15}")
    print("-" * 75)
    
    for stake in small_stake_values:
        calculator = ArbitrageCalculator(bankroll=5000)  # Bankroll suficiente para cálculos
        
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
            
            # Define perfil baseado no valor
            if stake <= 30:
                perfil = "Micro"
                color = Fore.CYAN
            elif stake <= 50:
                perfil = "Iniciante"
                color = Fore.GREEN
            elif stake <= 100:
                perfil = "Básico"
                color = Fore.YELLOW
            else:
                perfil = "Intermediário"
                color = Fore.MAGENTA
            
            results.append({
                'Aposta': stake,
                'Lucro': guaranteed_profit,
                'ROI': roi,
                'Retorno_Total': total_return,
                'Perfil': perfil
            })
            
            print(f"{color}R$ {stake:<8.0f}   R$ {guaranteed_profit:<8.2f}   {roi:<7.2f}%   R$ {total_return:<10.2f}   {perfil:<15}{Style.RESET_ALL}")
    
    # Análise por perfil
    if results:
        print(f"\n{Fore.MAGENTA}📈 ANÁLISE POR PERFIL DE INVESTIDOR:")
        print(f"{'='*60}")
        
        perfis = {}
        for result in results:
            perfil = result['Perfil']
            if perfil not in perfis:
                perfis[perfil] = []
            perfis[perfil].append(result)
        
        for perfil, dados in perfis.items():
            melhor = max(dados, key=lambda x: x['Lucro'])
            
            if perfil == "Micro":
                color = Fore.CYAN
                desc = "Para quem quer começar com muito pouco risco"
            elif perfil == "Iniciante":
                color = Fore.GREEN  
                desc = "Ideal para aprender sem pressão"
            elif perfil == "Básico":
                color = Fore.YELLOW
                desc = "Equilibrio entre segurança e retorno"
            else:
                color = Fore.MAGENTA
                desc = "Para quem já tem experiência"
            
            print(f"\n{color}💎 {perfil.upper()}:")
            print(f"   Descrição: {desc}")
            print(f"   Aposta recomendada: R$ {melhor['Aposta']:.0f}")
            print(f"   Lucro esperado: R$ {melhor['Lucro']:.2f}")
            print(f"   ROI: {melhor['ROI']:.2f}%{Style.RESET_ALL}")

def show_small_stake_breakdown():
    """Mostra detalhamento de uma aposta pequena"""
    
    print(f"\n{Fore.CYAN}🎯 EXEMPLO DETALHADO - APOSTA DE R$ 50")
    print(f"{'='*60}")
    
    stake_total = 50
    
    # Odds de exemplo (da oportunidade atual)
    odds_example = {
        'home_win': {'odds': 3.52, 'bookmaker': 'betfair'},
        'draw': {'odds': 3.33, 'bookmaker': 'superbet'},
        'away_win': {'odds': 2.53, 'bookmaker': 'bet365'}
    }
    
    print(f"{Fore.YELLOW}💰 Aposta Total: R$ {stake_total:.2f}")
    print(f"🎯 Objetivo: Lucro baixo, mas sem risco")
    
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
    
    print(f"\n📊 Como dividir os R$ 50:")
    print(f"🏠 Vitória Casa ({odds_example['home_win']['bookmaker']}): R$ {home_stake:.2f}")
    print(f"🤝 Empate ({odds_example['draw']['bookmaker']}): R$ {draw_stake:.2f}")
    print(f"✈️  Vitória Fora ({odds_example['away_win']['bookmaker']}): R$ {away_stake:.2f}")
    
    guaranteed_profit = min(home_return, draw_return, away_return) - stake_total
    roi = (guaranteed_profit / stake_total) * 100
    
    print(f"\n{Fore.GREEN}✅ RESULTADO GARANTIDO:")
    print(f"💎 Lucro: R$ {guaranteed_profit:.2f}")
    print(f"📈 ROI: {roi:.2f}%")
    print(f"💰 Você recebe de volta: R$ {stake_total + guaranteed_profit:.2f}")
    print(f"☕ Lucro suficiente para: Um lanche ou café!")
    print(f"{Style.RESET_ALL}")

def show_configuration_examples():
    """Mostra exemplos de configuração para apostas menores"""
    
    print(f"\n{Fore.CYAN}⚙️ CONFIGURAÇÕES PARA APOSTAS MENORES")
    print(f"{'='*60}")
    
    configs = [
        {
            'nome': 'MICRO APOSTADOR',
            'bankroll': 200,
            'percentage': 10,
            'aposta_max': 20,
            'lucro_esperado': '0.50 - 1.00',
            'perfil': 'Estudante, primeiro emprego'
        },
        {
            'nome': 'INICIANTE',
            'bankroll': 500,
            'percentage': 10,
            'aposta_max': 50,
            'lucro_esperado': '1.00 - 2.50',
            'perfil': 'Quer aprender com segurança'
        },
        {
            'nome': 'CONSERVADOR',
            'bankroll': 1000,
            'percentage': 8,
            'aposta_max': 80,
            'lucro_esperado': '2.00 - 4.00',  
            'perfil': 'Baixo risco, ganhos consistentes'
        },
        {
            'nome': 'BÁSICO',
            'bankroll': 1500,
            'percentage': 10,
            'aposta_max': 150,
            'lucro_esperado': '3.00 - 7.50',
            'perfil': 'Equilibrio entre risco e retorno'
        }
    ]
    
    for config in configs:
        print(f"\n{Fore.YELLOW}🎯 {config['nome']}:")
        print(f"   Bankroll: R$ {config['bankroll']}")
        print(f"   Porcentagem: {config['percentage']}%")  
        print(f"   Aposta máxima: R$ {config['aposta_max']}")
        print(f"   Lucro esperado: R$ {config['lucro_esperado']}")
        print(f"   Perfil: {config['perfil']}")
        
        print(f"\n   {Fore.CYAN}📝 Para usar no config.py:")
        print(f"   BANKROLL = {config['bankroll']}")
        print(f"   MAX_STAKE_PERCENTAGE = {config['percentage']}.0{Style.RESET_ALL}")

def main():
    """Função principal da demonstração"""
    demonstrate_small_bets()
    show_small_stake_breakdown()
    show_configuration_examples()
    
    print(f"\n{Fore.GREEN}🎯 VANTAGENS DAS APOSTAS MENORES:")
    print(f"{'='*50}")
    print(f"✅ BAIXO RISCO - Perda máxima controlada")
    print(f"✅ APRENDIZADO - Ideal para ganhar experiência")
    print(f"✅ SEM PRESSÃO - Valores que não fazem falta")
    print(f"✅ CONSISTÊNCIA - Pequenos lucros regulares")
    print(f"✅ ESCALABILIDADE - Pode aumentar gradualmente")
    print(f"{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}💡 DICA: Comece pequeno, aprenda o sistema, depois aumente!")
    print(f"📈 Mesmo R$ 1-2 de lucro por dia = R$ 30-60 por mês!")
    print(f"{Style.RESET_ALL}")

if __name__ == "__main__":
    main()