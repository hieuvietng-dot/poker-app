from flask import Flask, jsonify, render_template
import random, itertools
from collections import Counter

app = Flask(_name_)

ranks = "23456789TJQKA"
suits = "shdc"

def create_deck():
    return [r+s for r in ranks for s in suits]

def deal_cards(deck, n=9):
    random.shuffle(deck)
    players = [deck[i*2:(i+1)*2] for i in range(n)]
    return players, deck[n*2:]

def hand_rank(hand):
    values = sorted([ranks.index(c[0]) for c in hand], reverse=True)
    counts = Counter(values)
    most = counts.most_common()

    if most[0][1] == 4: return (7, most[0][0])
    if most[0][1] == 3 and most[1][1] == 2: return (6, most[0][0])
    if most[0][1] == 3: return (3, most[0][0])
    if most[0][1] == 2 and most[1][1] == 2: return (2, values)
    if most[0][1] == 2: return (1, values)
    return (0, values)

def best_hand(cards):
    return max(hand_rank(list(c)) for c in itertools.combinations(cards, 5))

def simulate(players, board, deck):
    wins = [0]*len(players)
    for _ in range(500):
        d = deck[:]
        random.shuffle(d)
        b = board + d[:5-len(board)]
        scores = [best_hand(p+b) for p in players]
        m = max(scores)
        for i,s in enumerate(scores):
            if s == m: wins[i]+=1
    return [round(w/5,1) for w in wins]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/deal")
def deal():
    deck = create_deck()
    players, rem = deal_cards(deck)
    board = []
    return jsonify({
        "players": players,
        "board": board,
        "equity": simulate(players, board, rem)
    })

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=10000)
