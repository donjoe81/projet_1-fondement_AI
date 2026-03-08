from cell import Cell, TypeCell
from random import randint
import random
random.seed(42)
class Game:
    N = 16 # Le labyrinthe sera de taille N*N
    NOMBRE_MAXIMUN_DE_MUR = 12
    def __init__(self):
        self.cells = [[None for _ in range(0, Game.N)] for _ in range(0, Game.N)] # On remplit les case du labyrinthe avec le valeur None par defaut
        self.init()
        self.init_children()
        self.init_heuristic()
        

    # permet de generer la labyrinthe et de placer les obsacles
    def init(self):
        nbr_de_mur = 0
        for i in range (0, self.N) :
            for j in range(0, self.N) :
                if i == 1 and j == 1 :
                    self.cells[i][j] = Cell(i, j, type=TypeCell.START)
                elif i == self.N -2 and j == self.N -2 :
                    self.cells[i][j] = Cell(i, j, type=TypeCell.END)
                elif i == 0 or j == 0 or i == self.N -1 or j == self.N-1 :
                    self.cells[i][j] = Cell(i, j,  type=TypeCell.NO_EMPTY)
                else :
                    mur = randint(1, 10000) # On fait un random pour afficher un obstacle ou no
                    # on va supposer que si le nombre genérer est un multiple de 7 on place un obstacle
                    if mur % 7 == 0 and nbr_de_mur < Game.NOMBRE_MAXIMUN_DE_MUR and not (i == j == 1) and not (i == j == self.N-1 ): #
                        self.cells[i][j] = Cell(i, j, type=TypeCell.NO_EMPTY)
                        nbr_de_mur+=1 
                    else:
                        self.cells[i][j] = Cell(i, j, type=TypeCell.EMPTY)
    # Permet pour chaque cellule d'initialiser les enfants            
    def init_children(self):
        for i in range(0, Game.N):
            for j in range(0, Game.N):
                cell = self.get_cell(i, j)
                if cell :
                    cell.left = self.get_empty_cell(cell.x, cell.y-1)
                    cell.right = self.get_empty_cell(cell.x, cell.y+1)
                    cell.up = self.get_empty_cell(cell.x-1, cell.y)
                    cell.down = self.get_empty_cell(cell.x+1, cell.y)
    #permet de dessiner le labyrinthe de bas
    def draw_labyrinthe(self):
        for i in range(0, Game.N):
            for j in range(0, Game.N):
                print(self.cells[i][j], end="\t")
            print()
    # inisialise l'heuristic pour chaque cellule
    def init_heuristic(self) :
        for i in range(0, Game.N):
            for j in range(0, Game.N):
                cell = self.get_cell(i, j)
                if cell :
                    cell.set_heuristic(self.get_cell(self.N -2,self.N -2))

    def get_cell (self, x, y):
        if x < 0 or x >= Game.N or y < 0 or y >= Game.N:
            return None
        return self.cells[x][y]

    def get_empty_cell(self, x, y):
        cell = self.get_cell(x, y)
        if cell and  cell.type != TypeCell.NO_EMPTY :
                return cell
        return None
    
    """
        permet de representer le labyrinthe avec le chemin parcouru ou le chemin solution.
        parametre :
            path : chemin parcouru ou solution
            is_visited : True => path est le chemin visité, False => path est le chemin solution
    """
    def display_with_path(self, path = [], is_visited_path = True):
        for i in range(0, Game.N):
            for j in range(0, Game.N):
                if path is not None and self.cells[i][j] in path and self.cells[i][j] != TypeCell.END.value and self.cells[i][j] != TypeCell.START.value :
                    if is_visited_path :
                        print(TypeCell.VISITED.value, end="\t")
                    else :
                        print(TypeCell.ROAD.value, end="\t")
                else :
                    print(self.cells[i][j], end="\t")
            print()
            
    # permet de réinitialiser les cellules
    def reset(self) :
        for i in range(Game.N):
            for j in range(Game.N):
                self.cells[i][j].parent = None
                self.cells[i][j].treated = False