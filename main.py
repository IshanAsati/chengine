import bulletchess as bc
from bulletchess.utils import evaluate as eval
import random
board = bc.Board()

while board not in bc.CHECKMATE or board not in bc.DRAW:
	if board.turn == bc.WHITE:
		move = bc.Move.from_uci(input("Enter Move: "))
		if move in board.legal_moves():
			print("legal")
			board.apply(move)
		else:
			print("illigal")
	else:
		best_score = float("inf")
		best_move = None
		legal_move = board.legal_moves()
		for i in legal_move:
			board.apply(i)
			score = eval(board)
			board.undo()
			if score < best_score:
				best_move = i
				best_score = score
		move = random.choice(legal_move)
		board.apply(best_move)
		print(best_score)
	print(board)

print(board)
