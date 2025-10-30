import numpy as np
from typing import Dict, List, Tuple, Optional
import logging
from config import MIN_PROFIT_PERCENTAGE, MAX_STAKE_PERCENTAGE, BANKROLL

class ArbitrageCalculator:
    """
    Classe para calcular oportunidades de arbitragem esportiva
    """
    
    def __init__(self, bankroll: float = BANKROLL):
        self.bankroll = bankroll
        self.logger = logging.getLogger(__name__)
    
    def calculate_implied_probability(self, odds: float) -> float:
        """Calcula a probabilidade implícita das odds"""
        return 1.0 / odds
    
    def find_best_odds(self, match: Dict) -> Dict:
        """
        Encontra as melhores odds para cada resultado entre todas as casas
        """
        best_odds = {
            'home_win': {'odds': 0, 'bookmaker': ''},
            'draw': {'odds': 0, 'bookmaker': ''},
            'away_win': {'odds': 0, 'bookmaker': ''}
        }
        
        for bookmaker, odds in match['bookmakers'].items():
            for outcome in ['home_win', 'draw', 'away_win']:
                if outcome in odds and odds[outcome] > best_odds[outcome]['odds']:
                    best_odds[outcome]['odds'] = odds[outcome]
                    best_odds[outcome]['bookmaker'] = bookmaker
        
        return best_odds
    
    def check_arbitrage_opportunity(self, best_odds: Dict) -> Tuple[bool, float]:
        """
        Verifica se existe oportunidade de arbitragem
        Retorna (existe_oportunidade, margem_de_lucro)
        """
        total_implied_prob = 0
        
        for outcome in best_odds.values():
            if outcome['odds'] > 0:
                total_implied_prob += self.calculate_implied_probability(outcome['odds'])
        
        # Se a soma das probabilidades implícitas < 1, existe arbitragem
        arbitrage_exists = total_implied_prob < 1.0
        profit_margin = (1.0 - total_implied_prob) * 100 if arbitrage_exists else 0
        
        return arbitrage_exists, profit_margin
    
    def calculate_stakes(self, best_odds: Dict, total_stake: float) -> Dict:
        """
        Calcula quanto apostar em cada resultado para garantir lucro
        """
        stakes = {}
        total_implied_prob = 0
        
        # Calcula probabilidades implícitas
        for outcome, data in best_odds.items():
            if data['odds'] > 0:
                total_implied_prob += self.calculate_implied_probability(data['odds'])
        
        # Calcula stakes proporcionais
        for outcome, data in best_odds.items():
            if data['odds'] > 0:
                implied_prob = self.calculate_implied_probability(data['odds'])
                stake_proportion = implied_prob / total_implied_prob
                stake_amount = total_stake * stake_proportion
                
                stakes[outcome] = {
                    'amount': round(stake_amount, 2),
                    'bookmaker': data['bookmaker'],
                    'odds': data['odds'],
                    'potential_return': round(stake_amount * data['odds'], 2)
                }
        
        return stakes
    
    def calculate_guaranteed_profit(self, stakes: Dict) -> float:
        """Calcula o lucro garantido da arbitragem"""
        if not stakes:
            return 0
        
        total_stake = sum(stake['amount'] for stake in stakes.values())
        min_return = min(stake['potential_return'] for stake in stakes.values())
        
        return round(min_return - total_stake, 2)
    
    def analyze_match(self, match: Dict) -> Optional[Dict]:
        """
        Análise completa de um jogo para oportunidades de arbitragem
        """
        best_odds = self.find_best_odds(match)
        has_arbitrage, profit_margin = self.check_arbitrage_opportunity(best_odds)
        
        if not has_arbitrage or profit_margin < MIN_PROFIT_PERCENTAGE:
            return None
        
        # Calcula stake baseado na porcentagem máxima do bankroll
        max_stake = self.bankroll * (MAX_STAKE_PERCENTAGE / 100)
        stakes = self.calculate_stakes(best_odds, max_stake)
        guaranteed_profit = self.calculate_guaranteed_profit(stakes)
        
        analysis = {
            'match_id': match['id'],
            'match_info': {
                'home_team': match['home_team'],
                'away_team': match['away_team'],
                'league': match['league'],
                'date': match['date']
            },
            'arbitrage_found': True,
            'profit_margin': round(profit_margin, 2),
            'best_odds': best_odds,
            'recommended_stakes': stakes,
            'guaranteed_profit': guaranteed_profit,
            'total_stake': sum(stake['amount'] for stake in stakes.values()),
            'roi': round((guaranteed_profit / sum(stake['amount'] for stake in stakes.values())) * 100, 2)
        }
        
        self.logger.info(f"Arbitragem encontrada: {match['home_team']} vs {match['away_team']} - "
                        f"Lucro: R$ {guaranteed_profit} ({analysis['roi']}%)")
        
        return analysis
    
    def analyze_all_matches(self, matches: List[Dict]) -> List[Dict]:
        """
        Analisa todos os jogos e retorna apenas aqueles com oportunidades de arbitragem
        """
        arbitrage_opportunities = []
        
        for match in matches:
            analysis = self.analyze_match(match)
            if analysis:
                arbitrage_opportunities.append(analysis)
        
        # Ordena por margem de lucro (maior primeiro)
        arbitrage_opportunities.sort(key=lambda x: x['profit_margin'], reverse=True)
        
        self.logger.info(f"Encontradas {len(arbitrage_opportunities)} oportunidades de arbitragem")
        return arbitrage_opportunities
    
    def get_risk_assessment(self, analysis: Dict) -> Dict:
        """
        Avalia o risco da oportunidade de arbitragem
        """
        profit_margin = analysis['profit_margin']
        total_stake = analysis['total_stake']
        
        risk_level = 'Baixo'
        if profit_margin < 2.0:
            risk_level = 'Alto'
        elif profit_margin < 5.0:
            risk_level = 'Médio'
        
        risk_factors = []
        if profit_margin < 2.0:
            risk_factors.append('Margem de lucro muito baixa')
        if total_stake > self.bankroll * 0.15:
            risk_factors.append('Stake alto em relação ao bankroll')
        
        return {
            'risk_level': risk_level,
            'risk_factors': risk_factors,
            'recommended': len(risk_factors) == 0
        }