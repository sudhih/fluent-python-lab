from collections import namedtuple

Card = namedtuple('Card', ('rank', 'suit'))

class FrenchDeck:
	ranks = [str(n) for n in range(2, 11)] + list('JQKA')
	suits = 'spades diamonds hearts clubs'.split()

	def __init__(self):
		self.__cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

	def __len__(self):
		return len(self.__cards)

	def __getitem__(self, position):
		return self.__cards[position]

def card_order(card):
	"""
	Orders cards of deck by its rank with Aces being the heighest, then by
	suit in the order of spades(hieghest), hearts, diamond, club(lowest)
	"""
	suit_orders = dict(spades=3, hearts=2, diamonds=1, clubs=0)
	rank_order = FrenchDeck.ranks.index(card.rank)
	suit_order = suit_orders[card.suit]
	return rank_order * len(suit_orders) + suit_order
