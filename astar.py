from maze import Game
from cell import Cell, TypeCell

class ASTAR:

    def __init__(self, game: Game):
        self.game = game
        self.path = None
        self.travelled_path = []

    def a_star(self):
        open_list = []

        start : Cell = self.game.cells[1][1]
        end :Cell = self.game.cells[Game.N-2][Game.N-2]

        start.cost = 0

        open_list.append(start)

        while open_list:
            # On prend la cellule avec le plus petit f(n) = g(n) + h(n)
            current = min(open_list, key=lambda c: c.cost + c.heuristic)

            if current == end:
                self.path = self.reconstruct_path(end)
                return self.path
                
            open_list.remove(current)
            self.travelled_path.append(current)

            neighbors = [current.left, current.right, current.up, current.down]

            for neighbor in neighbors:
                if neighbor is None:
                    continue

                if neighbor.type == TypeCell.NO_EMPTY:
                    continue

                if neighbor in self.travelled_path:
                    continue

                tentative_g = current.cost + 1

                if neighbor not in open_list:
                    open_list.append(neighbor)
                elif tentative_g >= neighbor.cost:
                    continue

                neighbor.parent = current
                neighbor.cost = tentative_g
        
        return None  # Aucun chemin trouvé
    


    def reconstruct_path(self, end: Cell):
        path = []
        current = end

        while current.parent is not None:
            path.append(current)
            current = current.parent
        
        path.reverse()
        return path

    
    def display_path(self):
        print('chemin : S', end=' ')
        self.path = [self.game.cells[1][1]] + self.path
        if self.path :
            for cell in self.path :
                print(cell.to_string(), end=' ')
        print()

    
