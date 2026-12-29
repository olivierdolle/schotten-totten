import pytest

from .card import Card, Value
from .color import Color
from .game import Game


@pytest.mark.parametrize(
    "player, message",
    (("player_1", "Player 1 wins"), ("player_2", "Player 2 wins")),
)
def test_announces_winner_of_five_stones(capsys, player, message):
    game = Game()
    # four stones already owned, none of them three in a row
    for index in (0, 1, 3, 4):
        game.border_stones[index].owner = player
    for value in (Value.ONE, Value.TWO):
        game.border_stones[6].add_card(player, Card(Color.RED, value))
    other = "player_2" if player == "player_1" else "player_1"
    for value in (Value.ONE, Value.TWO, Value.FOUR):
        game.border_stones[6].add_card(other, Card(Color.BLUE, value))

    assert game.step(player, Card(Color.RED, Value.THREE), 6) == player
    assert message in capsys.readouterr().out
