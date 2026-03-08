from maze import Game
from cell import TypeCell
class DFS:
    
    def __init__(self, game):
        self.game = game
        self.visited_order=[]
        self.path = []

    def dfs(self, cell):
        if cell is None:
            return False

        if cell.treated:
            return False

        cell.set_treated(True)
        self.visited_order.append(cell)

        # Si END trouvé
        if cell.type == TypeCell.END:
            return True

        # Ordre : droite → bas → gauche → haut

        if cell.right and not cell.right.treated:
            cell.right.parent = cell
            if self.dfs(cell.right):
                return True

        if cell.down and not cell.down.treated:
            cell.down.parent = cell
            if self.dfs(cell.down):
                return True

        if cell.left and not cell.left.treated:
            cell.left.parent = cell
            if self.dfs(cell.left):
                return True

        if cell.up and not cell.up.treated:
            cell.up.parent = cell
            if self.dfs(cell.up):
                return True

        return False

    
    def get_paths(self):
        # Trouver END
        end_cell = None
        for i in range(Game.N):
            for j in range(Game.N):
                if self.game.cells[i][j].type == TypeCell.END:
                    end_cell = self.game.cells[i][j]

        # Reconstruire chemin solution
        solution_path = []
        current = end_cell
        while current:
            solution_path.append(current)
            current = current.parent

        solution_path.reverse()
        self.path = solution_path

        return solution_path, self.visited_order
    
    def display_path(self):
        print('chemin : S', end=' ')
        if self.path :
            for cell in self.path :
                print(cell.to_string(), end=' ')
        print()