from pathlib import Path
import sys

ProjectRoot = Path(__file__).resolve().parent.parent
sys.path.append(str(ProjectRoot))

from core.material_manager import MaterialManager
import json

ConfigPath = ProjectRoot / "config" / "last_session.json"

Manager = MaterialManager()

InboxPath = ProjectRoot / "inbox"

Files = list(InboxPath.glob("*"))

if not Files:
    print("No Hay Archivos En Inbox".title())
    exit()

def load_last_session():

    DefaultData = {
        "subject": "Lengua",
        "year": "2026"
    }

    if not ConfigPath.exists():
        return DefaultData

    try:
        with open(ConfigPath, "r") as File:
            return json.load(File)
    except:
        return DefaultData

def save_last_session(SubjectName, Year):

    Data = {
        "subject": SubjectName,
        "year": Year
    }

    with open(ConfigPath, "w") as File:
        json.dump(Data, File)

Session = load_last_session()

LastSubject = Session["subject"]
LastYear = Session["year"]

for File in Files:

    print()
    print(f"Archivo Encontrado: {File.name}".title())

    SubjectName = input(f"Materia [{LastSubject}]: ").strip()
    if SubjectName == "":
        SubjectName = LastSubject

    Year = input(f"Año [{LastYear}]: ").strip()
    if Year == "":
        Year = LastYear
    TopicName = input("Tema: ").title()
    OptionalTitle = input("Titulo Opcional (Enter Para Ninguno): ").strip()
    if OptionalTitle == "":
        OptionalTitle = None
    MaterialType = input("Tipo (Teoria/Ejercicios/Tareas/Examenes/Resumenes): ").title()

    Manager.add_material(
        File,
        SubjectName,
        Year,
        TopicName,
        MaterialType,
        OptionalTitle
    )

save_last_session(SubjectName, Year)

print()
print("Todos Los Archivos Fueron Procesados".title())