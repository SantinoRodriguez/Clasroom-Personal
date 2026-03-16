from pathlib import Path
import sys

ProjectRoot = Path(__file__).resolve().parent.parent
sys.path.append(str(ProjectRoot))

from core.search_manager import SearchManager

Manager = SearchManager()

if len(sys.argv) < 2:
    Keyword = input("Buscar: ").strip()
else:
    Keyword = sys.argv[1]

Results = Manager.search_materials(Keyword)

if not Results:
    print("No Se Encontraron Resultados".title())
else:

    print("\nResultados:\n")

    for Subject, Topic, Type, Path in Results:

        print(f"{Subject} | {Topic} | {Type}")
        print(Path)
        print()