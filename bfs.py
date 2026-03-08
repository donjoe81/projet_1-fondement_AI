from cell import TypeCell
from maze import Game
from collections import deque

class BFS :
    def __init__(self, game):
        self.game = game
        self.travelled_path=[]
        self.path = []

    def bfs(self, start):

        queue = deque()
        queue.append(start)
        start.set_treated(True)

        while queue:
            current = queue.popleft()  # FIFO
            self.travelled_path.append(current)

            # Si END trouvé
            if current.type == TypeCell.END:
                self.path = self.reconstruct_path(current)
                return self.path
                

            # Ajouter voisins valides
            for neighbor in [current.right, current.down, current.left, current.up]:
                if neighbor and not neighbor.treated and neighbor.type != TypeCell.NO_EMPTY:
                    neighbor.set_treated(True)
                    neighbor.parent = current
                    queue.append(neighbor)
        
        return None


    def reconstruct_path(self, end_cell):
        solution_path = []
        current = end_cell
        while current:
            solution_path.append(current)
            current = current.parent
        
        solution_path.reverse()
        return solution_path

    def display_path(self):
        print('chemin : S', end=' ')
        if self.path :
            for cell in self.path :
                print(cell.to_string(), end=' ')
        print()