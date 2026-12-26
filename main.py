	import bulletchess as bc
	from bulletchess.utils import evaluate as eval
	import random
	board = bc.Board()
	def negamax(board, depth):
		if board in bc.CHECKMATE:
			return -999999 # high value for checkmate
		elif board in bc.DRAW:
			return 0 
		if depth == 0: # if depth is at 0 just evaluate the position once and pack it up and leave
			if board.turn == bc.WHITE:
				return eval(board)
			else:
				return -eval(board)
		best_score = float("-inf") #best score is negative infinity because after that any move i make will take its place 
		for move in board.legal_moves(): # checking for every legal move on the board rn
			board.apply(move) # apply move on board
			score = -negamax(board, depth -1) #then run negamax at -ve (recursion) and reduce 1 depth (depth = how many times it will recurse (how deep the search grows basically) hence we subtract 1 each time so after a certain point it hits our if depth ==0 clause)
			board.undo() # undo the move and the check if the score we received is better then the best score if so then we set it as the new best score and we do this until all legal moves are exhausted so the best score will be that of the best move
			if score > best_score:
				best_score = score
		return best_score
	while board not in bc.CHECKMATE and board not in bc.DRAW:
		if board.turn == bc.WHITE:
			move = bc.Move.from_uci(input("Enter Move: ")) #get user move
			if move in board.legal_moves():
				print("legal")
				board.apply(move)
			else:
				print("illigal") #move illigal
		else:
			best_score = float("-inf")
			best_move = None
			legal_move = board.legal_moves()
			for i in legal_move:
				board.apply(i)
				score = -negamax(board, 2) #negamax gives score of a the board after the move i was played
				board.undo()
				if score > best_score:
					best_move = i
					best_score = score
			# move = random.choice(legal_move)
			board.apply(best_move) #best negamax
			print(best_score)
		print(board)

	print(board)
