from flask import Flask, render_template, request, abort

app = Flask(__name__)

# Swap this list for a database (SQLite, etc.) later.
GAMES = [
    {
        "slug": "hearts",
        "name": "Hearts",
        "category": "trick-taking",
        "min": 3, "max": 5,
        "summary": "Avoid taking tricks containing hearts or the Queen of Spades.",
        "rules": [
            "Deal all cards out. Each player passes a few cards to a neighbor.",
            "Play tricks; you must follow the led suit if you can.",
            "Hearts are worth 1 point each and the Queen of Spades 13. Low score wins.",
            "Taking every point-card ('shooting the moon') flips the scoring against your opponents.",
        ],
    },
    {
        "slug": "spades",
        "name": "Spades",
        "category": "trick-taking",
        "min": 4, "max": 4,
        "summary": "Partnership game: bid how many tricks you'll take, then try to hit it.",
        "rules": [
            "Four players in two partnerships; deal all 13 cards each.",
            "Each player bids a number of tricks; partners' bids are combined.",
            "Spades are always trump.",
            "Meet your bid for points; extra tricks ('bags') carry penalties if they pile up.",
        ],
    },
    {
        "slug": "gin-rummy",
        "name": "Gin Rummy",
        "category": "rummy",
        "min": 2, "max": 2,
        "summary": "Form sets and runs, then knock when your leftover cards are low.",
        "rules": [
            "Deal 10 cards each. Each turn, draw one card and discard one.",
            "Group cards into sets (same rank) or runs (same suit in sequence).",
            "Knock when your unmatched cards total 10 points or less.",
            "The difference in unmatched points scores for the winner of the hand.",
        ],
    },
    {
        "slug": "rummy",
        "name": "Rummy",
        "category": "rummy",
        "min": 2, "max": 6,
        "summary": "Draw, meld sets and runs, and be first to empty your hand.",
        "rules": [
            "Deal cards. fewer cards per player depending on how many are playing (10 for two players. 7 for three to four players. 6 for five to six players. etc.).",
            "On your turn, draw from the stock or discard pile.",
            "Lay down sets of cards or runs, and add cards to existing melds.",
            "Finish by discarding your last card; others score their remaining cards.",
        ],
    },
    {
        "slug": "crazy-eights",
        "name": "Crazy Eights",
        "category": "shedding",
        "min": 2, "max": 7,
        "summary": "Match the top card by suit or rank. Eights are wild.",
        "rules": [
            "Deal 5 cards each (7 for two players); flip one to start the discard pile.",
            "Play a card matching the top card's suit or rank.",
            "An eight can be played any time and lets you choose the new suit.",
            "If you can't play, draw. First to empty their hand wins.",
        ],
    },
    {
        "slug": "klondike",
        "name": "Klondike Solitaire",
        "category": "solitaire",
        "min": 1, "max": 1,
        "summary": "The classic one-player gameþ sort the whole deck into four suit piles :]",
        "rules": [
            "Deal seven columns of 1 to 7 cards each; only the top card of each column is face up.",
            "Build columns downward in alternating colors (red on black, black on red).",
            "Move aces to the foundations and build each suit up from ace to king.",
            "Draw from the stock to the waste pile; only a king can fill an empty column.",
        ],
    },
    {
        "slug": "go-fish",
        "name": "Go Fish",
        "category": "matching",
        "min": 2, "max": 6,
        "summary": "Ask others for cards to collect sets of four.",
        "rules": [
            "Deal 5-7 cards each; the rest form the draw pile.",
            "Ask another player for a rank you hold.",
            "If they have it, they hand over all of them. Otherwise, 'Go Fish' and draw.",
            "Collect sets of four; most sets wins.",
        ],
    },
]

CATEGORIES = [
    {"value": "trick-taking", "label": "Trick-taking", "icon": "style"},
    {"value": "rummy", "label": "Rummy", "icon": "swap_horiz"},
    {"value": "shedding", "label": "Shedding", "icon": "delete_sweep"},
    {"value": "matching", "label": "Matching", "icon": "extension"},
    {"value": "solitaire", "label": "Solitaire", "icon": "person"},
]

PLAYER_OPTIONS = [1, 2, 3, 4]  # the last one means "4+"


def filter_games(categories, players):
    results = GAMES
    if categories:
        results = [g for g in results if g["category"] in categories]
    if players:
        if players >= PLAYER_OPTIONS[-1]:
            results = [g for g in results if g["max"] >= players]
        else:
            results = [g for g in results if g["min"] <= players <= g["max"]]
    return results


@app.route("/")
def index():
    selected_categories = request.args.getlist("category")
    players = request.args.get("players", type=int)  # None when nothing chosen

    # With no filters this returns every game, so the Games table is never empty.
    games = filter_games(selected_categories, players)

    return render_template(
        "index.html",
        categories=CATEGORIES,
        player_options=PLAYER_OPTIONS,
        selected_categories=selected_categories,
        selected_players=players,
        games=games,
    )


@app.route("/game/<slug>")
def game(slug):
    match = next((g for g in GAMES if g["slug"] == slug), None)
    if match is None:
        abort(404)
    return render_template("game.html", game=match)


if __name__ == "__main__":
    app.run(debug=True)