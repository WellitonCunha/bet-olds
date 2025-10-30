import requests
import time
import random
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging
from config import USER_AGENTS, REQUEST_DELAY, TIMEOUT, MAX_RETRIES

class OddsScraper:
    """
    Classe para coletar odds de diferentes casas de apostas
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.logger = logging.getLogger(__name__)
        
    def get_random_headers(self) -> Dict[str, str]:
        """Retorna headers aleatórios para evitar detecção"""
        return {
            'User-Agent': random.choice(USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def make_request(self, url: str, retries: int = MAX_RETRIES) -> Optional[requests.Response]:
        """Faz requisição HTTP com retry e tratamento de erros"""
        for attempt in range(retries):
            try:
                headers = self.get_random_headers()
                response = self.session.get(url, headers=headers, timeout=TIMEOUT)
                
                if response.status_code == 200:
                    return response
                elif response.status_code == 429:  # Too Many Requests
                    wait_time = (2 ** attempt) * REQUEST_DELAY
                    self.logger.warning(f"Rate limited. Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                else:
                    self.logger.warning(f"HTTP {response.status_code} for {url}")
                    
            except requests.exceptions.RequestException as e:
                self.logger.error(f"Request failed for {url}: {e}")
                if attempt < retries - 1:
                    time.sleep(REQUEST_DELAY * (attempt + 1))
                    
        return None
    
    def get_matches_today(self) -> List[Dict]:
        """
        Simula a coleta de jogos do dia
        Na implementação real, faria scraping das casas de apostas
        """
        # Dados de exemplo - substitua por scraping real
        sample_matches = [
            {
                'id': 'racing_vs_flamengo_2024_10_29',
                'home_team': 'Racing',
                'away_team': 'Flamengo', 
                'league': 'Copa Libertadores',
                'date': datetime.now() + timedelta(hours=2),
                'bookmakers': {
                    'superbet': {
                        'home_win': 3.30,
                        'draw': 3.15,
                        'away_win': 2.32
                    },
                    'bet365': {
                        'home_win': 3.10,
                        'draw': 3.40,  # Aumentado para criar arbitragem
                        'away_win': 2.45
                    },
                    'betfair': {
                        'home_win': 3.65,  # Aumentado para criar arbitragem
                        'draw': 3.10,
                        'away_win': 2.25
                    }
                }
            },
            {
                'id': 'palmeiras_vs_santos_2024_10_29',
                'home_team': 'Palmeiras',
                'away_team': 'Santos',
                'league': 'Brasileirão',
                'date': datetime.now() + timedelta(hours=4),
                'bookmakers': {
                    'superbet': {
                        'home_win': 1.85,
                        'draw': 3.40,
                        'away_win': 4.20
                    },
                    'bet365': {
                        'home_win': 1.90,
                        'draw': 3.30,
                        'away_win': 4.00
                    },
                    'sportingbet': {
                        'home_win': 1.80,
                        'draw': 3.70,  # Aumentado para criar arbitragem
                        'away_win': 4.80   # Aumentado para criar arbitragem
                    }
                }
            }
        ]
        
        self.logger.info(f"Coletados {len(sample_matches)} jogos para hoje")
        return sample_matches
    
    def scrape_superbet(self, match_url: str) -> Optional[Dict]:
        """Scraping específico para Superbet"""
        # Implementação específica para Superbet
        # Retorna odds no formato padrão
        pass
    
    def scrape_bet365(self, match_url: str) -> Optional[Dict]:
        """Scraping específico para Bet365"""
        # Implementação específica para Bet365
        # Retorna odds no formato padrão
        pass
    
    def scrape_betfair(self, match_url: str) -> Optional[Dict]:
        """Scraping específico para Betfair"""
        # Implementação específica para Betfair
        # Retorna odds no formato padrão
        pass
    
    def update_odds(self, matches: List[Dict]) -> List[Dict]:
        """
        Atualiza as odds dos jogos fazendo scraping em tempo real
        """
        updated_matches = []
        
        for match in matches:
            self.logger.info(f"Atualizando odds para {match['home_team']} vs {match['away_team']}")
            
            # Simula delay entre requisições
            time.sleep(REQUEST_DELAY)
            
            # MODO DEMO: Simula variação nas odds (±10% para demonstração)
            import random
            updated_match = match.copy()
            updated_match['bookmakers'] = {}
            
            for bookmaker in match['bookmakers']:
                updated_match['bookmakers'][bookmaker] = {}
                for outcome in ['home_win', 'draw', 'away_win']:
                    original_odd = match['bookmakers'][bookmaker][outcome]
                    # Varia entre -10% e +10% para demonstração
                    variation = random.uniform(-0.10, 0.10)
                    new_odd = original_odd * (1 + variation)
                    updated_match['bookmakers'][bookmaker][outcome] = round(new_odd, 2)
            
            updated_matches.append(updated_match)
            
            # Na implementação real, substitua por:
            # updated_odds = self.scrape_real_odds(match['id'])
            # if updated_odds:
            #     match['bookmakers'] = updated_odds
            # updated_matches.append(match)
            
        return updated_matches