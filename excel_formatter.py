"""
Formatação avançada para Excel - Sistema de Arbitragem Esportiva
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import ColorScaleRule
from datetime import datetime
from typing import List, Dict

class ExcelFormatter:
    """Classe para criar arquivos Excel com formatação profissional"""
    
    def __init__(self):
        self.wb = Workbook()
        self.setup_styles()
    
    def setup_styles(self):
        """Define estilos padrão para o Excel"""
        # Estilo para headers
        self.header_style = NamedStyle(name="header")
        self.header_style.font = Font(bold=True, color="FFFFFF", size=12)
        self.header_style.fill = PatternFill(start_color="2F75B5", end_color="2F75B5", fill_type="solid")
        self.header_style.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        self.header_style.border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
        
        # Estilo para dados
        self.data_style = NamedStyle(name="data")
        self.data_style.alignment = Alignment(horizontal="center", vertical="center")
        self.data_style.border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
        
        # Estilo para valores monetários
        self.money_style = NamedStyle(name="money")
        self.money_style.alignment = Alignment(horizontal="right", vertical="center")
        self.money_style.border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
        
        # Estilo para percentuais
        self.percent_style = NamedStyle(name="percent")
        self.percent_style.alignment = Alignment(horizontal="center", vertical="center")
        self.percent_style.border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
        
        # Adiciona estilos ao workbook
        try:
            self.wb.add_named_style(self.header_style)
            self.wb.add_named_style(self.data_style)
            self.wb.add_named_style(self.money_style)
            self.wb.add_named_style(self.percent_style)
        except ValueError:
            # Estilos já existem
            pass
    
    def create_arbitrage_report(self, opportunities: List[Dict], filename: str = "arbitrage_report.xlsx"):
        """Cria relatório detalhado de oportunidades de arbitragem"""
        
        # Remove sheet padrão e cria nova
        if "Sheet" in self.wb.sheetnames:
            self.wb.remove(self.wb["Sheet"])
        
        # Cria sheets
        summary_ws = self.wb.create_sheet("Resumo Executivo")
        details_ws = self.wb.create_sheet("Detalhes das Oportunidades")
        
        # Cria resumo executivo
        self._create_summary_sheet(summary_ws, opportunities)
        
        # Cria detalhes das oportunidades
        self._create_details_sheet(details_ws, opportunities)
        
        # Define a primeira sheet como ativa
        self.wb.active = summary_ws
        
        # Salva arquivo
        self.wb.save(filename)
        return filename
    
    def _create_summary_sheet(self, ws, opportunities):
        """Cria a aba de resumo executivo"""
        ws.title = "Resumo Executivo"
        
        # Título principal
        ws.merge_cells('A1:F3')
        title_cell = ws['A1']
        title_cell.value = "🎯 RELATÓRIO DE ARBITRAGEM ESPORTIVA"
        title_cell.font = Font(bold=True, size=16, color="2F75B5")
        title_cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Data do relatório
        ws.merge_cells('A4:F4')
        date_cell = ws['A4']
        date_cell.value = f"Relatório gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}"
        date_cell.alignment = Alignment(horizontal="center")
        
        # Estatísticas gerais
        if opportunities:
            total_profit = sum(op['guaranteed_profit'] for op in opportunities)
            total_stake = sum(op['total_stake'] for op in opportunities)
            avg_roi = sum(op['roi'] for op in opportunities) / len(opportunities)
            
            stats_data = [
                ["📊 ESTATÍSTICAS GERAIS", ""],
                ["Total de Oportunidades:", len(opportunities)],
                ["Lucro Total Potencial:", f"R$ {total_profit:.2f}"],
                ["Investimento Total:", f"R$ {total_stake:.2f}"],
                ["ROI Médio:", f"{avg_roi:.2f}%"],
                ["Melhor Oportunidade:", f"R$ {max(op['guaranteed_profit'] for op in opportunities):.2f}"]
            ]
            
            start_row = 6
            for i, (label, value) in enumerate(stats_data):
                ws[f'A{start_row + i}'] = label
                ws[f'B{start_row + i}'] = value
                
                if i == 0:  # Header
                    ws[f'A{start_row + i}'].font = Font(bold=True, size=12)
                    ws.merge_cells(f'A{start_row + i}:B{start_row + i}')
                else:
                    ws[f'A{start_row + i}'].font = Font(bold=True)
            
            # Top oportunidades
            top_opportunities = sorted(opportunities, key=lambda x: x['guaranteed_profit'], reverse=True)[:5]
            
            headers = ["Rank", "Jogo", "Liga", "Lucro (R$)", "ROI (%)", "Risco"]
            start_row = 14
            
            # Header da tabela
            ws.merge_cells(f'A{start_row}:F{start_row}')
            ws[f'A{start_row}'] = "🏆 TOP 5 MELHORES OPORTUNIDADES"
            ws[f'A{start_row}'].font = Font(bold=True, size=12)
            ws[f'A{start_row}'].alignment = Alignment(horizontal="center")
            
            start_row += 2
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=start_row, column=col, value=header)
                cell.style = "header"
            
            # Dados das top oportunidades
            for i, op in enumerate(top_opportunities, 1):
                row = start_row + i
                match_info = op['match_info']
                
                data = [
                    i,
                    f"{match_info['home_team']} vs {match_info['away_team']}",
                    match_info['league'],
                    f"R$ {op['guaranteed_profit']:.2f}",
                    f"{op['roi']:.2f}%",
                    "Baixo" if op['profit_margin'] > 3 else "Médio" if op['profit_margin'] > 1.5 else "Alto"
                ]
                
                for col, value in enumerate(data, 1):
                    cell = ws.cell(row=row, column=col, value=value)
                    if col in [4, 5]:  # Valores monetários e percentuais
                        cell.style = "money" if col == 4 else "percent"
                    else:
                        cell.style = "data"
        
        # Ajusta largura das colunas
        self._adjust_column_widths(ws)
    
    def _create_details_sheet(self, ws, opportunities):
        """Cria a aba com detalhes das oportunidades"""
        ws.title = "Detalhes das Oportunidades"
        
        # Headers
        headers = [
            "Data", "Jogo", "Liga", "Margem (%)", "Lucro (R$)", "ROI (%)", "Stake Total (R$)",
            "Casa 1", "Resultado 1", "Odds 1", "Valor 1 (R$)",
            "Casa 2", "Resultado 2", "Odds 2", "Valor 2 (R$)",
            "Casa 3", "Resultado 3", "Odds 3", "Valor 3 (R$)", "Avaliação de Risco"
        ]
        
        # Escreve headers
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.style = "header"
        
        # Escreve dados
        for row_idx, op in enumerate(opportunities, 2):
            match_info = op['match_info']
            stakes = op['recommended_stakes']
            
            # Determina avaliação de risco
            risk = "🟢 Baixo" if op['profit_margin'] > 3 else "🟡 Médio" if op['profit_margin'] > 1.5 else "🔴 Alto"
            
            row_data = [
                match_info['date'].strftime('%d/%m/%Y %H:%M'),
                f"{match_info['home_team']} vs {match_info['away_team']}",
                match_info['league'],
                f"{op['profit_margin']:.2f}%",
                f"R$ {op['guaranteed_profit']:.2f}",
                f"{op['roi']:.2f}%",
                f"R$ {op['total_stake']:.2f}",
                
                stakes['home_win']['bookmaker'],
                "Vitória Casa",
                f"{stakes['home_win']['odds']:.2f}",
                f"R$ {stakes['home_win']['amount']:.2f}",
                
                stakes['draw']['bookmaker'],
                "Empate",
                f"{stakes['draw']['odds']:.2f}",
                f"R$ {stakes['draw']['amount']:.2f}",
                
                stakes['away_win']['bookmaker'],
                "Vitória Fora",
                f"{stakes['away_win']['odds']:.2f}",
                f"R$ {stakes['away_win']['amount']:.2f}",
                
                risk
            ]
            
            for col, value in enumerate(row_data, 1):
                cell = ws.cell(row=row_idx, column=col, value=value)
                # Aplica estilo baseado no tipo de coluna
                if col in [4, 5, 6, 7, 11, 15, 19]:  # Valores monetários e percentuais
                    cell.style = "money" if "R$" in str(value) else "percent"
                else:
                    cell.style = "data"
        
        # Adiciona formatação condicional para lucro
        if opportunities:
            profit_range = f"E2:E{len(opportunities) + 1}"
            rule = ColorScaleRule(
                start_type='min', start_color='FFEB9C',
                end_type='max', end_color='C6EFCE'
            )
            ws.conditional_formatting.add(profit_range, rule)
        
        # Ajusta largura das colunas
        self._adjust_column_widths(ws)
    
    def _adjust_column_widths(self, ws):
        """Ajusta automaticamente a largura das colunas"""
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)
            
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            
            adjusted_width = min(max_length + 3, 35)  # Máximo de 35 caracteres
            ws.column_dimensions[column_letter].width = adjusted_width

# Função auxiliar para usar no main.py
def create_advanced_excel_report(opportunities: List[Dict], filename: str = "arbitrage_advanced_report.xlsx"):
    """Cria relatório Excel avançado"""
    formatter = ExcelFormatter()
    return formatter.create_arbitrage_report(opportunities, filename)