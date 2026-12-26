import bulletchess as bc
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
		legal_move = board.legal_moves()
		move = random.choice(legal_move)
		board.apply(move)
	print(board)

print(board)
