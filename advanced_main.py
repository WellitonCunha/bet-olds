"""
Exemplo avançado de uso do sistema de arbitragem
Demonstra funcionalidades adicionais como notificações, persistência e análises
"""

import sys
import os
from typing import Dict, List
from datetime import datetime
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import ArbitrageBot
from utils import NotificationManager, DataPersistence, StatisticsAnalyzer, OddsValidator
from odds_scraper import OddsScraper
from arbitrage_calculator import ArbitrageCalculator
from config import BANKROLL
from colorama import Fore, Style, init

init()

class AdvancedArbitrageBot(ArbitrageBot):
    """Versão avançada do bot com funcionalidades extras"""
    
    def __init__(self, enable_notifications=False):
        super().__init__()
        
        # Configurações de notificação (desativadas por padrão)
        email_config = {
            'smtp_server': 'smtp.gmail.com',
            'from': 'seu_email@gmail.com',
            'to': 'destino@gmail.com',
            'password': 'sua_senha_app'  # Use senha de app do Gmail
        } if enable_notifications else None
        
        telegram_config = {
            'token': 'SEU_BOT_TOKEN',
            'chat_id': 'SEU_CHAT_ID'
        } if enable_notifications else None
        
        self.notification_manager = NotificationManager(email_config, telegram_config)
        self.persistence = DataPersistence()
        self.stats_analyzer = StatisticsAnalyzer()
        self.odds_validator = OddsValidator()
    
    def run_advanced_analysis(self):
        """Executa análise avançada com funcionalidades extras"""
        try:
            self.print_banner()
            
            # Coleta e validação de dados
            print(f"{Fore.CYAN}🔍 Coletando e validando dados...")
            matches = self.scraper.get_matches_today()
            
            if not matches:
                print(f"{Fore.RED}❌ Nenhum jogo encontrado.{Style.RESET_ALL}")
                return
            
            # Validação das odds
            valid_matches = []
            for match in matches:
                for bookmaker, odds in match['bookmakers'].items():
                    if self.odds_validator.validate_odds_format(odds):
                        suspicious = self.odds_validator.detect_suspicious_odds(odds)
                        if suspicious:
                            print(f"{Fore.YELLOW}⚠️  Odds suspeitas em {bookmaker}: {suspicious}{Style.RESET_ALL}")
                
                # Verifica consistência entre casas
                consistency = self.odds_validator.check_odds_consistency(match['bookmakers'])
                if consistency['has_inconsistencies']:
                    print(f"{Fore.YELLOW}⚠️  Inconsistências detectadas: {consistency['warnings']}{Style.RESET_ALL}")
                
                valid_matches.append(match)
            
            print(f"{Fore.GREEN}✅ {len(valid_matches)} jogos validados")
            
            # Atualização e análise
            print(f"{Fore.CYAN}🔄 Atualizando odds em tempo real...")
            updated_matches = self.scraper.update_odds(valid_matches)
            
            # Mostra mudanças nas odds (se houver)
            self.show_odds_changes(valid_matches, updated_matches)
            opportunities = self.calculator.analyze_all_matches(updated_matches)
            
            if opportunities:
                # Exibe oportunidades
                for opportunity in opportunities:
                    self.print_match_analysis(opportunity)
                    
                    # Envia notificações (se configuradas)
                    self.send_notifications(opportunity)
                
                # Salva dados em múltiplos formatos
                self.save_comprehensive_results(opportunities)
                
                # Análise estatística
                self.show_statistical_analysis(opportunities)
                
                # Resumo
                self.print_summary(opportunities)
                
            else:
                print(f"{Fore.RED}❌ Nenhuma oportunidade encontrada.{Style.RESET_ALL}")
                
        except Exception as e:
            self.logger.error(f"Erro na análise avançada: {e}")
            print(f"{Fore.RED}❌ Erro: {e}{Style.RESET_ALL}")
    
    def send_notifications(self, opportunity: Dict):
        """Envia notificações sobre oportunidade encontrada"""
        try:
            # Email
            if self.notification_manager.email_config:
                email_sent = self.notification_manager.send_email_notification(opportunity)
                if email_sent:
                    print(f"{Fore.GREEN}📧 Notificação por email enviada{Style.RESET_ALL}")
            
            # Telegram
            if self.notification_manager.telegram_config:
                telegram_sent = self.notification_manager.send_telegram_notification(opportunity)
                if telegram_sent:
                    print(f"{Fore.GREEN}📱 Notificação Telegram enviada{Style.RESET_ALL}")
                    
        except Exception as e:
            print(f"{Fore.RED}❌ Erro ao enviar notificações: {e}{Style.RESET_ALL}")
    
    def save_comprehensive_results(self, opportunities: List[Dict]):
        """Salva resultados em múltiplos formatos"""
        try:
            # CSV padrão
            self.save_results_to_csv(opportunities)
            
            # CSV detalhado
            self.persistence.save_to_csv_detailed(opportunities, "detailed_arbitrage_results.csv")
            
            # JSON para análise posterior
            self.persistence.save_opportunities_to_json(opportunities, "opportunities_history.json")
            
            print(f"{Fore.GREEN}💾 Dados salvos em múltiplos formatos{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}❌ Erro ao salvar dados: {e}{Style.RESET_ALL}")
    
    def show_statistical_analysis(self, opportunities: List[Dict]):
        """Exibe análise estatística das oportunidades"""
        try:
            # Carrega dados históricos (se existirem)
            historical_data = self.persistence.load_opportunities_from_json("opportunities_history.json")
            all_opportunities = historical_data + opportunities
            
            if len(all_opportunities) > 1:
                stats = self.stats_analyzer.analyze_historical_data(all_opportunities)
                
                print(f"\n{Fore.MAGENTA}📊 ANÁLISE ESTATÍSTICA HISTÓRICA")
                print(f"{Fore.CYAN}{'='*50}")
                print(f"{Fore.YELLOW}Total de Oportunidades Históricas: {stats['total_opportunities']}")
                print(f"Lucro Total Acumulado: R$ {stats['total_profit']:.2f}")
                print(f"ROI Médio Histórico: {stats['avg_roi']:.2f}%")
                print(f"Margem Média: {stats['avg_profit_margin']:.2f}%")
                print(f"Eficiência ROI: {stats['roi_efficiency']:.2f}%")
                
                # Top casas de apostas
                if stats['bookmaker_distribution']:
                    print(f"\n{Fore.YELLOW}📈 Top Casas de Apostas:")
                    sorted_bookmakers = sorted(
                        stats['bookmaker_distribution'].items(),
                        key=lambda x: x[1]['count'],
                        reverse=True
                    )
                    for bookmaker, data in sorted_bookmakers[:3]:
                        print(f"  {bookmaker}: {data['count']} apostas, R$ {data['total_stake']:.2f}")
                
                # Top ligas
                if stats['league_distribution']:
                    print(f"\n{Fore.YELLOW}🏆 Top Ligas:")
                    sorted_leagues = sorted(
                        stats['league_distribution'].items(),
                        key=lambda x: x[1]['total_profit'],
                        reverse=True
                    )
                    for league, data in sorted_leagues[:3]:
                        print(f"  {league}: {data['count']} oportunidades, R$ {data['total_profit']:.2f}")
                
                print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
                
        except Exception as e:
            print(f"{Fore.RED}❌ Erro na análise estatística: {e}{Style.RESET_ALL}")
    
    def show_odds_changes(self, original_matches: List[Dict], updated_matches: List[Dict]):
        """Mostra as mudanças nas odds após atualização"""
        changes_found = False
        
        for orig, updated in zip(original_matches, updated_matches):
            match_changes = []
            
            for bookmaker in orig['bookmakers']:
                for outcome in ['home_win', 'draw', 'away_win']:
                    orig_odd = orig['bookmakers'][bookmaker][outcome]
                    new_odd = updated['bookmakers'][bookmaker][outcome]
                    
                    if abs(orig_odd - new_odd) > 0.01:  # Mudança significativa
                        change_pct = ((new_odd - orig_odd) / orig_odd) * 100
                        color = Fore.GREEN if change_pct > 0 else Fore.RED
                        arrow = "↗️" if change_pct > 0 else "↘️"
                        
                        match_changes.append(f"  {bookmaker} {outcome}: {orig_odd:.2f} → {color}{new_odd:.2f}{Style.RESET_ALL} {arrow} ({change_pct:+.1f}%)")
                        changes_found = True
            
            if match_changes:
                print(f"\n{Fore.YELLOW}📊 Mudanças em {orig['home_team']} vs {orig['away_team']}:")
                for change in match_changes:
                    print(change)
        
        if not changes_found:
            print(f"{Fore.CYAN}📊 Nenhuma mudança significativa nas odds detectada{Style.RESET_ALL}")
    
    def run_monitoring_mode(self, interval_minutes: int = 30):
        """Executa monitoramento contínuo"""
        import time
        
        print(f"{Fore.CYAN}🔄 Iniciando modo de monitoramento (intervalo: {interval_minutes} min){Style.RESET_ALL}")
        
        while True:
            try:
                print(f"\n{Fore.CYAN}{'='*70}")
                print(f"🕐 Nova análise: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
                print(f"{'='*70}{Style.RESET_ALL}")
                
                self.run_advanced_analysis()
                
                print(f"\n{Fore.CYAN}⏳ Aguardando {interval_minutes} minutos para próxima análise...{Style.RESET_ALL}")
                time.sleep(interval_minutes * 60)
                
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}🛑 Monitoramento interrompido pelo usuário{Style.RESET_ALL}")
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Erro no monitoramento: {e}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}⏳ Aguardando 5 minutos antes de tentar novamente...{Style.RESET_ALL}")
                time.sleep(5 * 60)

def main():
    """Função principal com menu interativo"""
    print(f"{Fore.CYAN}🎯 SISTEMA AVANÇADO DE ARBITRAGEM ESPORTIVA{Style.RESET_ALL}")
    print("\nEscolha uma opção:")
    print("1. Análise única")
    print("2. Análise avançada com estatísticas")
    print("3. Modo monitoramento contínuo")
    print("4. Análise de dados históricos")
    print("0. Sair")
    
    try:
        choice = input(f"\n{Fore.YELLOW}Digite sua escolha (0-4): {Style.RESET_ALL}")
        
        if choice == "0":
            print("👋 Saindo...")
            return
        
        bot = AdvancedArbitrageBot(enable_notifications=False)  # Mude para True se configurar notificações
        
        if choice == "1":
            # Análise básica
            basic_bot = ArbitrageBot()
            basic_bot.run_analysis()
            
        elif choice == "2":
            # Análise avançada
            bot.run_advanced_analysis()
            
        elif choice == "3":
            # Monitoramento contínuo
            interval = input(f"{Fore.YELLOW}Intervalo em minutos (padrão 30): {Style.RESET_ALL}")
            interval = int(interval) if interval.isdigit() else 30
            bot.run_monitoring_mode(interval)
            
        elif choice == "4":
            # Análise histórica
            historical_data = bot.persistence.load_opportunities_from_json("opportunities_history.json")
            if historical_data:
                stats = bot.stats_analyzer.analyze_historical_data(historical_data)
                bot.show_statistical_analysis([])
            else:
                print(f"{Fore.RED}❌ Nenhum dado histórico encontrado{Style.RESET_ALL}")
        
        else:
            print(f"{Fore.RED}❌ Opção inválida{Style.RESET_ALL}")
            
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}👋 Programa interrompido pelo usuário{Style.RESET_ALL}")
    except ValueError:
        print(f"{Fore.RED}❌ Entrada inválida{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}❌ Erro: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()