import requests
from rich.table import Table
from rich.console import Console
from rich.text import Text
import re

class Item:
    def __init__(self, name, description, image, craft, price, matches, pickrate, winrate):
        self.name = name
        self.description = description
        self.image = image
        self.craft = craft
        self.price = price
        self.matches = matches
        self.pickrate = pickrate
        self.winrate = winrate
    


class Hero:
    def __init__(self, name, image,
                 carry_matches, carry_winrate,
                 hard_support_matches, hard_support_winrate,
                 mid_matches, mid_winrate,
                 offlane_matches, offlane_winrate,
                 support_matches, support_winrate,
                 all_matches=None, winrate=None, pickrate=None):
        self.name = name
        self.image = image
        self.matches = all_matches
        self.pickrate = pickrate
        self.winrate = winrate
        self.carry_matches = carry_matches
        self.carry_winrate = carry_winrate
        self.hard_support_matches = hard_support_matches
        self.hard_support_winrate = hard_support_winrate
        self.mid_matches = mid_matches
        self.mid_winrate = mid_winrate
        self.offlane_matches = offlane_matches
        self.offlane_winrate = offlane_winrate
        self.support_matches = support_matches
        self.support_winrate = support_winrate

console = Console() 
        
class Parser():



    def __init__(self):
        self.heroeslink = 'https://dota2protracker.com/api/heroes/list'
        self.session = requests.Session()
        self.headers = {
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 YaBrowser/26.4.0.0 Safari/537.36'
        }
        
    def parse_heroes(self) -> list[dict]:
        '''
        Parse heroes from protracker.gg
        '''
        data = self.session.get(self.heroeslink, headers = self.headers).json()
        result = []

        for hero in data:
            result.append({
                'hero name': hero['displayName'],
                'win rate': hero['all winrate'],
                'matches': hero['all matches'],
                'pos 1 wr': hero['pos 1 winrate'],
                'pos 2 wr': hero['pos 2 winrate'],
                'pos 3 wr': hero['pos 3 winrate'],
                'pos 4 wr': hero['pos 4 winrate'],
                'pos 5 wr': hero['pos 5 winrate'],
            })

        table = Table(title = 'heroes stats')
        table.add_column('Hero', style ='cyan'),
        table.add_column('Matches', justify = 'right'),
        table.add_column('Winrate', justify = 'right'),
        table.add_column('carry wr', justify = 'right'),
        table.add_column('mid wr', justify = 'right'),
        table.add_column('hardlane wr', justify = 'right'),
        table.add_column('support wr', justify = 'right'),
        table.add_column('hard support wr', justify = 'right')

        for h in result:
            table.add_row(
                h['hero name'],
                str(h["matches"]),
                Text(f"{h['win rate']*100:.1f}%", style="green" if h['win rate'] > 0.5 else "red"),
                Text(f"{h['pos 1 wr']*100:.1f}%", style="green" if h['pos 1 wr'] > 0.5 else "red"),
                Text(f"{h['pos 2 wr']*100:.1f}%", style="green" if h['pos 2 wr'] > 0.5 else "red"),
                Text(f"{h['pos 3 wr']*100:.1f}%", style="green" if h['pos 3 wr'] > 0.5 else "red"),
                Text(f"{h['pos 4 wr']*100:.1f}%", style="green" if h['pos 4 wr'] > 0.5 else "red"),
                Text(f"{h['pos 5 wr']*100:.1f}%", style="green" if h['pos 5 wr'] > 0.5 else "red"),
            )

        console.print(table)
        return result

        
    
    def parse_items(self) -> list[Item]:
        self.itemslink = ''
        '''
        Parse items from protracker.gg
        '''
        data = self.session.get()
    
    
    def run(self):
        items = self.parse_items()
        heroes = self.parse_heroes()
    
    
if __name__ == "__main__":
    parser = Parser()
    parser.run()

