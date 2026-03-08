from time import time
from maze import Game
from dfs import DFS
from bfs import BFS
from astar import ASTAR
from cell import Cell
import os
os.system("mode con: cols=150 lines=600")

g = Game()
print("------------------------- DFS --------------------------")
dfs = DFS(g)
t0= time()
found = dfs.dfs(g.cells[1][1])
print(f'Temps DFS: {time()-t0}')
if found :
    solution_path, visited_order = dfs.get_paths()
    print('Labyrinthe de de base')
    g.draw_labyrinthe()
    print('Labyrinthe avec chemin parcourru')
    g.display_with_path(visited_order, False)
    print('Labyrinthe avec chemin solution trouvée')
    g.display_with_path(solution_path, True)
    print('Chemin solution trouvée')
    dfs.display_path()
    print(f'Longueur : {len(solution_path)}, Noeuds : {len(visited_order)}')
else : 
    print("DFS n'as pas trouvé de solution")

print()
print("------------------------- BFS  --------------------------")

g.reset()

bfs = BFS(g)
t0=time()
path = bfs.bfs(g.cells[1][1])
print(f'Temps DFS: {time()-t0}')
if path :
    print('Labyrinthe de de base')
    g.draw_labyrinthe()
    print('Labyrinthe avec chemin parcourru')
    g.display_with_path(bfs.travelled_path, False)
    print('Labyrinthe avec chemin solution trouvée')
    g.display_with_path(path, True)
    print('Chemin solution trouvée')
    bfs.display_path()
    print(f'Longueur : {len(path)}, Noeuds : {len(bfs.travelled_path)}')
   
else:
    print("l'algo BFS n'a pas trouvé de solution")

print()

print("------------------------- A-astar --------------------------")

g.reset()

astart = ASTAR(g)
t0 = time()
path = astart.a_star()
print(f'Temps DFS: {time()-t0}')

if path :
    print('Labyrinthe de de base')
    g.draw_labyrinthe()
    print('Labyrinthe avec chemin parcourru')
    g.display_with_path(astart.travelled_path, False)

    print('Labyrinthe avec chemin solution trouvée')
    g.display_with_path(path, True)
    print('Chemin solution trouvée')
    astart.display_path()
    print(f'Longueur : {len(path)}, Noeuds : {len(astart.travelled_path)}')
    
else :
    print("L'algo A* n'a pas trouvé de solution")




if __name__ == "__main__":
    input("Appuyez sur Entrée pour quitter...")