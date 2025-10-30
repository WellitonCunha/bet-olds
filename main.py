import logging
from datetime import datetime
from typing import List, Dict
from colorama import Fore, Back, Style, init
import pandas as pd
from odds_scraper import OddsScraper
from arbitrage_calculator import ArbitrageCalculator
from config import BANKROLL, LOG_LEVEL, LOG_FILE

# Inicializa colorama para Windows
init()

class ArbitrageBot:
    """
    Classe principal que coordena todo o sistema de arbitragem
    """
    
    def __init__(self):
        self.setup_logging()
        self.scraper = OddsScraper()
        self.calculator = ArbitrageCalculator(BANKROLL)
        self.logger = logging.getLogger(__name__)
        
    def setup_logging(self):
        """Configura o sistema de logging"""
        logging.basicConfig(
            level=getattr(logging, LOG_LEVEL),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(LOG_FILE, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
    
    def print_banner(self):
        """Exibe banner inicial"""
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}🎯 SISTEMA DE ARBITRAGEM ESPORTIVA 🎯")
        print(f"{Fore.CYAN}{'='*70}")
        print(f"{Fore.YELLOW}Bankroll: R$ {BANKROLL:,.2f}")
        print(f"{Fore.YELLOW}Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"{Fore.CYAN}{'='*70}\n{Style.RESET_ALL}")
    
    def print_match_analysis(self, analysis: Dict):
        """Exibe análise detalhada de uma oportunidade"""
        match_info = analysis['match_info']
        
        print(f"\n{Fore.GREEN}🏆 OPORTUNIDADE DE ARBITRAGEM ENCONTRADA!")
        print(f"{Fore.CYAN}{'='*50}")
        print(f"{Fore.WHITE}Jogo: {match_info['home_team']} vs {match_info['away_team']}")
        print(f"Liga: {match_info['league']}")
        print(f"Data: {match_info['date'].strftime('%d/%m/%Y %H:%M')}")
        print(f"\n{Fore.YELLOW}📊 ANÁLISE FINANCEIRA:")
        print(f"Margem de Lucro: {analysis['profit_margin']:.2f}%")
        print(f"Lucro Garantido: R$ {analysis['guaranteed_profit']:.2f}")
        print(f"ROI: {analysis['roi']:.2f}%")
        print(f"Stake Total: R$ {analysis['total_stake']:.2f}")
        
        print(f"\n{Fore.MAGENTA}💰 APOSTAS RECOMENDADAS:")
        print(f"{'Resultado':<15} {'Casa':<12} {'Odds':<8} {'Valor':<12} {'Retorno':<12}")
        print("-" * 65)
        
        outcomes_pt = {
            'home_win': f'{match_info["home_team"]} Win',
            'draw': 'Empate',
            'away_win': f'{match_info["away_team"]} Win'
        }
        
        for outcome, stake_info in analysis['recommended_stakes'].items():
            outcome_name = outcomes_pt.get(outcome, outcome)
            print(f"{outcome_name:<15} {stake_info['bookmaker']:<12} "
                  f"{stake_info['odds']:<8.2f} R$ {stake_info['amount']:<8.2f} "
                  f"R$ {stake_info['potential_return']:<8.2f}")
        
        # Avaliação de risco
        risk_assessment = self.calculator.get_risk_assessment(analysis)
        risk_color = Fore.GREEN if risk_assessment['risk_level'] == 'Baixo' else \
                    Fore.YELLOW if risk_assessment['risk_level'] == 'Médio' else Fore.RED
        
        print(f"\n{risk_color}⚠️  AVALIAÇÃO DE RISCO: {risk_assessment['risk_level']}")
        if risk_assessment['risk_factors']:
            for factor in risk_assessment['risk_factors']:
                print(f"   • {factor}")
        
        recommendation = "✅ RECOMENDADO" if risk_assessment['recommended'] else "❌ NÃO RECOMENDADO"
        print(f"\n{Fore.WHITE}{recommendation}")
        print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")
    
    def print_summary(self, opportunities: List[Dict]):
        """Exibe resumo das oportunidades encontradas"""
        if not opportunities:
            print(f"{Fore.RED}❌ Nenhuma oportunidade de arbitragem encontrada hoje.{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.GREEN}📈 RESUMO DAS OPORTUNIDADES")
        print(f"{Fore.CYAN}{'='*50}")
        
        total_profit = sum(op['guaranteed_profit'] for op in opportunities)
        total_stake = sum(op['total_stake'] for op in opportunities)
        avg_roi = sum(op['roi'] for op in opportunities) / len(opportunities)
        
        print(f"{Fore.YELLOW}Total de Oportunidades: {len(opportunities)}")
        print(f"Lucro Total Potencial: R$ {total_profit:.2f}")
        print(f"Stake Total Necessário: R$ {total_stake:.2f}")
        print(f"ROI Médio: {avg_roi:.2f}%")
        
        if total_stake <= BANKROLL:
            print(f"{Fore.GREEN}✅ Bankroll suficiente para todas as oportunidades")
        else:
            print(f"{Fore.RED}⚠️  Bankroll insuficiente. Necessário: R$ {total_stake:.2f}")
        
        print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    
    def run_analysis(self):
        """Executa análise completa de arbitragem"""
        try:
            self.print_banner()
            
            print(f"{Fore.CYAN}🔍 Coletando jogos do dia...")
            matches = self.scraper.get_matches_today()
            
            if not matches:
                print(f"{Fore.RED}❌ Nenhum jogo encontrado para hoje.{Style.RESET_ALL}")
                return
            
            print(f"{Fore.GREEN}✅ {len(matches)} jogos encontrados")
            
            print(f"{Fore.CYAN}🔄 Atualizando odds...")
            original_matches = [match.copy() for match in matches]  # Backup para comparação
            updated_matches = self.scraper.update_odds(matches)
            
            # Mostra mudanças nas odds
            self.show_odds_changes(original_matches, updated_matches)
            
            print(f"{Fore.CYAN}📊 Analisando oportunidades de arbitragem...")
            opportunities = self.calculator.analyze_all_matches(updated_matches)
            
            # Exibe análises detalhadas
            for opportunity in opportunities:
                self.print_match_analysis(opportunity)
            
            # Exibe resumo
            self.print_summary(opportunities)
            
            # Salva resultados em CSV
            if opportunities:
                self.save_results_to_csv(opportunities)
                print(f"{Fore.GREEN}💾 Resultados salvos em 'arbitrage_results.csv'{Style.RESET_ALL}")
            
        except Exception as e:
            self.logger.error(f"Erro durante análise: {e}")
            print(f"{Fore.RED}❌ Erro durante a análise: {e}{Style.RESET_ALL}")
    
    def save_results_to_csv(self, opportunities: List[Dict]):
        """Salva resultados em arquivo CSV formatado para Excel"""
        data = []
        for op in opportunities:
            match_info = op['match_info']
            data.append({
                'Data': match_info['date'].strftime('%d/%m/%Y %H:%M'),
                'Jogo': f"{match_info['home_team']} vs {match_info['away_team']}",
                'Liga': match_info['league'],
                'Margem_Lucro_%': f"{op['profit_margin']:.2f}%",
                'Lucro_Garantido_R$': f"R$ {op['guaranteed_profit']:.2f}",
                'ROI_%': f"{op['roi']:.2f}%",
                'Stake_Total_R$': f"R$ {op['total_stake']:.2f}",
                'Casa_Casa': op['recommended_stakes']['home_win']['bookmaker'],
                'Odds_Casa': f"{op['recommended_stakes']['home_win']['odds']:.2f}",
                'Valor_Casa_R$': f"R$ {op['recommended_stakes']['home_win']['amount']:.2f}",
                'Casa_Empate': op['recommended_stakes']['draw']['bookmaker'],
                'Odds_Empate': f"{op['recommended_stakes']['draw']['odds']:.2f}",
                'Valor_Empate_R$': f"R$ {op['recommended_stakes']['draw']['amount']:.2f}",
                'Casa_Fora': op['recommended_stakes']['away_win']['bookmaker'],
                'Odds_Fora': f"{op['recommended_stakes']['away_win']['odds']:.2f}",
                'Valor_Fora_R$': f"R$ {op['recommended_stakes']['away_win']['amount']:.2f}"
            })
        
        df = pd.DataFrame(data)
        
        # Salva CSV com separador correto para Excel brasileiro
        df.to_csv('arbitrage_results.csv', index=False, encoding='utf-8-sig', sep=';')
        
        # Salva também em formato Excel nativo com formatação melhorada
        try:
            from openpyxl import Workbook
            from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
            
            # Cria workbook do Excel
            wb = Workbook()
            ws = wb.active
            ws.title = "Oportunidades de Arbitragem"
            
            # Headers
            headers = [
                'Data', 'Jogo', 'Liga', 'Margem Lucro (%)', 'Lucro Garantido (R$)', 
                'ROI (%)', 'Stake Total (R$)', 'Casa (Vitória Casa)', 'Odds (Casa)', 
                'Valor (Casa)', 'Casa (Empate)', 'Odds (Empate)', 'Valor (Empate)',
                'Casa (Vitória Fora)', 'Odds (Fora)', 'Valor (Fora)'
            ]
            
            # Escreve headers com formatação
            header_font = Font(bold=True, color="FFFFFF")
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
            
            # Escreve dados
            for row_idx, op in enumerate(opportunities, 2):
                match_info = op['match_info']
                stakes = op['recommended_stakes']
                
                row_data = [
                    match_info['date'].strftime('%d/%m/%Y %H:%M'),
                    f"{match_info['home_team']} vs {match_info['away_team']}",
                    match_info['league'],
                    f"{op['profit_margin']:.2f}%",
                    f"R$ {op['guaranteed_profit']:.2f}",
                    f"{op['roi']:.2f}%",
                    f"R$ {op['total_stake']:.2f}",
                    stakes['home_win']['bookmaker'],
                    f"{stakes['home_win']['odds']:.2f}",
                    f"R$ {stakes['home_win']['amount']:.2f}",
                    stakes['draw']['bookmaker'],
                    f"{stakes['draw']['odds']:.2f}",
                    f"R$ {stakes['draw']['amount']:.2f}",
                    stakes['away_win']['bookmaker'],
                    f"{stakes['away_win']['odds']:.2f}",
                    f"R$ {stakes['away_win']['amount']:.2f}"
                ]
                
                for col, value in enumerate(row_data, 1):
                    ws.cell(row=row_idx, column=col, value=value)
            
            # Ajusta largura das colunas
            for col in ws.columns:
                max_length = 0
                column = col[0].column_letter
                for cell in col:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 30)
                ws.column_dimensions[column].width = adjusted_width
            
            # Salva arquivo Excel
            wb.save('arbitrage_results.xlsx')
            print(f"{Fore.GREEN}📊 Arquivo Excel formatado salvo: 'arbitrage_results.xlsx'{Style.RESET_ALL}")
            
            # Cria também relatório avançado
            try:
                from excel_formatter import create_advanced_excel_report
                advanced_filename = create_advanced_excel_report(opportunities)
                print(f"{Fore.GREEN}📈 Relatório Excel avançado salvo: '{advanced_filename}'{Style.RESET_ALL}")
            except ImportError:
                pass
            
        except ImportError:
            # Fallback simples
            df.to_excel('arbitrage_results.xlsx', index=False)
            print(f"{Fore.GREEN}📊 Arquivo Excel salvo: 'arbitrage_results.xlsx'{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️  Erro ao criar Excel: {e}{Style.RESET_ALL}")
    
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
                print(f"\n{Fore.YELLOW}📊 Mudanças detectadas em {orig['home_team']} vs {orig['away_team']}:")
                for change in match_changes:
                    print(change)
        
        if not changes_found:
            print(f"{Fore.CYAN}📊 Odds mantidas estáveis desde a última consulta{Style.RESET_ALL}")

def main():
    """Função principal"""
    bot = ArbitrageBot()
    bot.run_analysis()

if __name__ == "__main__":
    main()