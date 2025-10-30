"""
Utilitários para o sistema de arbitragem esportiva
"""

import json
import csv
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import requests

class NotificationManager:
    """Gerencia notificações por email e Telegram"""
    
    def __init__(self, email_config: Dict = None, telegram_config: Dict = None):
        self.email_config = email_config
        self.telegram_config = telegram_config
    
    def send_email_notification(self, opportunity: Dict):
        """Envia notificação por email sobre oportunidade encontrada"""
        # Funcionalidade de email temporariamente desabilitada
        # Para habilitar, instale e configure os módulos de email apropriados
        print("📧 Notificação por email não configurada")
        return False
    
    def send_telegram_notification(self, opportunity: Dict):
        """Envia notificação via Telegram"""
        if not self.telegram_config:
            return False
            
        try:
            message = f"""
🎯 *ARBITRAGEM ENCONTRADA!*

*Jogo:* {opportunity['match_info']['home_team']} vs {opportunity['match_info']['away_team']}
*Liga:* {opportunity['match_info']['league']}
*Data:* {opportunity['match_info']['date'].strftime('%d/%m/%Y %H:%M')}

💰 *Lucro Garantido:* R$ {opportunity['guaranteed_profit']:.2f}
📈 *ROI:* {opportunity['roi']:.2f}%
📊 *Margem:* {opportunity['profit_margin']:.2f}%

*Apostas Recomendadas:*
"""
            
            for outcome, stake in opportunity['recommended_stakes'].items():
                message += f"\n• {outcome}: R$ {stake['amount']:.2f} @ {stake['odds']:.2f} ({stake['bookmaker']})"
            
            url = f"https://api.telegram.org/bot{self.telegram_config['token']}/sendMessage"
            data = {
                'chat_id': self.telegram_config['chat_id'],
                'text': message,
                'parse_mode': 'Markdown'
            }
            
            response = requests.post(url, data=data)
            return response.status_code == 200
            
        except Exception as e:
            print(f"Erro ao enviar Telegram: {e}")
            return False

class DataPersistence:
    """Gerencia persistência de dados"""
    
    @staticmethod
    def save_opportunities_to_json(opportunities: List[Dict], filename: str = "opportunities.json"):
        """Salva oportunidades em JSON"""
        try:
            # Converte datetime para string para serialização JSON
            serializable_opportunities = []
            for opp in opportunities:
                opp_copy = opp.copy()
                opp_copy['match_info']['date'] = opp_copy['match_info']['date'].isoformat()
                serializable_opportunities.append(opp_copy)
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(serializable_opportunities, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Erro ao salvar JSON: {e}")
            return False
    
    @staticmethod
    def load_opportunities_from_json(filename: str = "opportunities.json") -> List[Dict]:
        """Carrega oportunidades do JSON"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                opportunities = json.load(f)
            
            # Converte string de volta para datetime
            for opp in opportunities:
                opp['match_info']['date'] = datetime.fromisoformat(opp['match_info']['date'])
            
            return opportunities
        except Exception as e:
            print(f"Erro ao carregar JSON: {e}")
            return []
    
    @staticmethod
    def save_to_csv_detailed(opportunities: List[Dict], filename: str = "detailed_results.csv"):
        """Salva resultados detalhados em CSV"""
        try:
            fieldnames = [
                'timestamp', 'match_id', 'home_team', 'away_team', 'league', 'match_date',
                'profit_margin', 'guaranteed_profit', 'roi', 'total_stake',
                'home_bookmaker', 'home_odds', 'home_stake',
                'draw_bookmaker', 'draw_odds', 'draw_stake',
                'away_bookmaker', 'away_odds', 'away_stake'
            ]
            
            # Salva CSV com separador correto para Excel brasileiro
            with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=';')
                writer.writeheader()
                
                for opp in opportunities:
                    stakes = opp['recommended_stakes']
                    row = {
                        'timestamp': datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
                        'match_id': opp['match_id'],
                        'home_team': opp['match_info']['home_team'],
                        'away_team': opp['match_info']['away_team'],
                        'league': opp['match_info']['league'],
                        'match_date': opp['match_info']['date'].strftime('%d/%m/%Y %H:%M'),
                        'profit_margin': f"{opp['profit_margin']:.2f}%",
                        'guaranteed_profit': f"R$ {opp['guaranteed_profit']:.2f}",
                        'roi': f"{opp['roi']:.2f}%",
                        'total_stake': f"R$ {opp['total_stake']:.2f}",
                        'home_bookmaker': stakes['home_win']['bookmaker'],
                        'home_odds': f"{stakes['home_win']['odds']:.2f}",
                        'home_stake': f"R$ {stakes['home_win']['amount']:.2f}",
                        'draw_bookmaker': stakes['draw']['bookmaker'],
                        'draw_odds': f"{stakes['draw']['odds']:.2f}",
                        'draw_stake': f"R$ {stakes['draw']['amount']:.2f}",
                        'away_bookmaker': stakes['away_win']['bookmaker'],
                        'away_odds': f"{stakes['away_win']['odds']:.2f}",
                        'away_stake': f"R$ {stakes['away_win']['amount']:.2f}"
                    }
                    writer.writerow(row)
            
            # Também salva em Excel se possível
            try:
                import pandas as pd
                # Converte os dados para DataFrame
                excel_data = []
                for opp in opportunities:
                    stakes = opp['recommended_stakes']
                    excel_data.append({
                        'Timestamp': datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
                        'ID_Jogo': opp['match_id'],
                        'Time_Casa': opp['match_info']['home_team'],
                        'Time_Fora': opp['match_info']['away_team'],
                        'Liga': opp['match_info']['league'],
                        'Data_Jogo': opp['match_info']['date'].strftime('%d/%m/%Y %H:%M'),
                        'Margem_Lucro': f"{opp['profit_margin']:.2f}%",
                        'Lucro_Garantido': f"R$ {opp['guaranteed_profit']:.2f}",
                        'ROI': f"{opp['roi']:.2f}%",
                        'Stake_Total': f"R$ {opp['total_stake']:.2f}",
                        'Casa_Vitoria_Casa': stakes['home_win']['bookmaker'],
                        'Odds_Vitoria_Casa': f"{stakes['home_win']['odds']:.2f}",
                        'Valor_Vitoria_Casa': f"R$ {stakes['home_win']['amount']:.2f}",
                        'Casa_Empate': stakes['draw']['bookmaker'],
                        'Odds_Empate': f"{stakes['draw']['odds']:.2f}",
                        'Valor_Empate': f"R$ {stakes['draw']['amount']:.2f}",
                        'Casa_Vitoria_Fora': stakes['away_win']['bookmaker'],
                        'Odds_Vitoria_Fora': f"{stakes['away_win']['odds']:.2f}",
                        'Valor_Vitoria_Fora': f"R$ {stakes['away_win']['amount']:.2f}"
                    })
                
                df = pd.DataFrame(excel_data)
                excel_filename = filename.replace('.csv', '.xlsx')
                df.to_excel(excel_filename, index=False, engine='openpyxl')
                print(f"📊 Arquivo Excel salvo: '{excel_filename}'")
            except ImportError:
                pass
            
            return True
        except Exception as e:
            print(f"Erro ao salvar CSV detalhado: {e}")
            return False

class StatisticsAnalyzer:
    """Analisa estatísticas das oportunidades"""
    
    @staticmethod
    def analyze_historical_data(opportunities: List[Dict]) -> Dict:
        """Analisa dados históricos de oportunidades"""
        if not opportunities:
            return {}
        
        total_opportunities = len(opportunities)
        total_profit = sum(opp['guaranteed_profit'] for opp in opportunities)
        total_stake = sum(opp['total_stake'] for opp in opportunities)
        avg_roi = sum(opp['roi'] for opp in opportunities) / total_opportunities
        avg_profit_margin = sum(opp['profit_margin'] for opp in opportunities) / total_opportunities
        
        # Análise por casa de apostas
        bookmaker_stats = {}
        for opp in opportunities:
            for outcome, stake in opp['recommended_stakes'].items():
                bookmaker = stake['bookmaker']
                if bookmaker not in bookmaker_stats:
                    bookmaker_stats[bookmaker] = {'count': 0, 'total_stake': 0}
                bookmaker_stats[bookmaker]['count'] += 1
                bookmaker_stats[bookmaker]['total_stake'] += stake['amount']
        
        # Análise por liga
        league_stats = {}
        for opp in opportunities:
            league = opp['match_info']['league']
            if league not in league_stats:
                league_stats[league] = {'count': 0, 'total_profit': 0}
            league_stats[league]['count'] += 1
            league_stats[league]['total_profit'] += opp['guaranteed_profit']
        
        return {
            'total_opportunities': total_opportunities,
            'total_profit': round(total_profit, 2),
            'total_stake': round(total_stake, 2),
            'avg_roi': round(avg_roi, 2),
            'avg_profit_margin': round(avg_profit_margin, 2),
            'roi_efficiency': round((total_profit / total_stake) * 100, 2) if total_stake > 0 else 0,
            'bookmaker_distribution': bookmaker_stats,
            'league_distribution': league_stats
        }

class OddsValidator:
    """Valida odds e detecta inconsistências"""
    
    @staticmethod
    def validate_odds_format(odds: Dict) -> bool:
        """Valida formato das odds"""
        required_fields = ['home_win', 'draw', 'away_win']
        
        for field in required_fields:
            if field not in odds:
                return False
            if not isinstance(odds[field], (int, float)):
                return False
            if odds[field] <= 1.0:  # Odds devem ser > 1.0
                return False
        
        return True
    
    @staticmethod
    def detect_suspicious_odds(odds: Dict, threshold: float = 10.0) -> List[str]:
        """Detecta odds suspeitas (muito altas ou baixas)"""
        warnings = []
        
        for outcome, odd in odds.items():
            if odd > threshold:
                warnings.append(f"Odds muito altas para {outcome}: {odd}")
            elif odd < 1.01:
                warnings.append(f"Odds muito baixas para {outcome}: {odd}")
        
        return warnings
    
    @staticmethod
    def check_odds_consistency(all_odds: Dict) -> Dict:
        """Verifica consistência entre diferentes casas"""
        inconsistencies = []
        
        # Coleta todas as odds por outcome
        outcomes_data = {'home_win': [], 'draw': [], 'away_win': []}
        
        for bookmaker, odds in all_odds.items():
            for outcome in outcomes_data.keys():
                if outcome in odds:
                    outcomes_data[outcome].append(odds[outcome])
        
        # Verifica se há diferenças muito grandes
        for outcome, odds_list in outcomes_data.items():
            if len(odds_list) > 1:
                min_odd = min(odds_list)
                max_odd = max(odds_list)
                diff_percentage = ((max_odd - min_odd) / min_odd) * 100
                
                if diff_percentage > 50:  # Diferença > 50%
                    inconsistencies.append(f"Grande variação em {outcome}: {min_odd:.2f} - {max_odd:.2f} ({diff_percentage:.1f}%)")
        
        return {
            'has_inconsistencies': len(inconsistencies) > 0,
            'warnings': inconsistencies
        }