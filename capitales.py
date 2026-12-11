import sys
from random import randint
from os.path import exists,dirname
entryLenght = len(sys.argv) 
if entryLenght == 1 :
    print("\nInformation: Ce script peut être utilisé dans le terminal avec des paramètres additionnels.\n") 
if entryLenght > 6  :
    print("Ce script ne peut fonctionner avec plus de 7 arguments pour l'instant.")#se serait fait bloquer plus tard. on sauve du temps
    sys.exit()


def getTwoLists(list : list[str]) -> tuple[list[int], list[str]] :
    """En prévision et prération de plus de modularité pour d'autres sytèmes à venir.
    ~ 
    Différentie et convertie les int des strings en deux listes distinctes"""
    intList = []
    stringList = []
    for string in list :
        if string.isnumeric() : intList.append(int(string))
        else : stringList.append(string)
    return (intList,stringList)


def fill(list1 : list, list2 : list, rElement = None, appAtFull : bool | None = False) -> list :
    """Remplis d'un liste selon une autre, les espaces considérés comme vides.
    ~
    pour fusionner après avoir séparé.
    """
    full = False
    l = len(list1)
    for var in list2 :
        if full :
            list1.append(var)
            continue
        if rElement in list1 :
            list1[list1.index(rElement)] = var
        else : 
            full = True
            if not appAtFull : 
                print("\nErreur de Valeur : Plus de valeurs de type '"+ type(var).__name__+ "' ont été données que le nombre que programme n'en récupère :",var,"\n")
                sys.exit()
            list1.append(var)
    return list1

def understand(list: list[str],guide : list[str],gap :str | None = None) :
    """Permet de repositionnner et classer les entrées, selon une liste de préfixes.
    ~
    distingue les valeurs signées et nonsignées dans des listes différentes.
    <i>la liste signée fait <b>toujours</b>la même taille.
    """
    indicatedList = []
    notIndicated = []
    for i in range(len(guide)) :
        indicatedList.append(gap) 
    hasIndic = False
    for text in list :
        hasIndic = False
        position = 0
        for indic in guide :
            if text.startswith(indic) :
                indicatedList[position] = text.removeprefix(indic)
                hasIndic = True
            position += 1
        if (not hasIndic) :
            notIndicated.append(text)
    return (indicatedList, notIndicated) #pour éviter que ce qui n'est pas indiqué soit effacé.


def refering(*args : int|None, l : list) : #sert à rien ? il faut les None, je crois, pour les questions. On retire les questions ?
    """Permet d'affecter à un tuple d'arguments une liste et de garder la valeur d'un élément si son parallèle vaut None. 
    ~
    si le nombre des arguments donnés dépasse le nombre d'objets dans liste, il ne renvoie pas d'erreur."""
    arguments = list(args)
    lenA = len(args)
    index = 0
    while index < lenA and index < len(l) :
        if not(l[index] is None) :
            arguments[index] = l[index]
        index += 1
    return tuple(arguments)
    
def toIntVerify(list : list[str]) -> list[int] :
    """A dû être faite juste pour vérifier les valeurs pointées."""
    intlist = []
    for t in list : #-1 va être une des valeurs indicateurs
        if  t is None :
            intlist.append(t)
            continue
        if t == "" :#techniqement de sert que pour 1 seule variable
            intlist.append(-1)
            continue
        if t.isnumeric() :
            intlist.append(int(t))
        else :
            print("\nErreur de Valeur : Une valeur pointée pour être un nombre n'en serait pas un : '" + t+"'\n")
            sys.exit()
    return intlist

def listBool(entry : str, guide : tuple) :
    """Déclare la présence ou l'absence de signes donnés dans une chaine de caractères.
    ~
    En des valeurs booléennes <code><i>True</i></code> ou <code><i>False</i></code>"""
    modificators = []
    index = 0
    errors = 0
    for i in range(len(guide)) :
        modificators.append(False)
    if entry is None : return modificators
    for s in entry :
        if s in guide :
            modificators[guide.index(s)] = True
        else : errors += 1
        index += 1
    if errors > 0 : print("Il y a eu",errors,"erreur(s) au niveau des spécifications : spécification inconnue.")
    return modificators 

def useInputs() -> tuple :
    """Petit ajustement d'encapsulation pour ne pas avoir trop de variables globales."""
    rules = ["/n:","/m:","/sm:","/st:","/of:","/sf:","/:"]#nombre;mode;savemode;originFile;saveFile;specifications
    entries,unsigned = understand(sys.argv[1:],rules) #le premier est le script. je crois. Donc on ne le compte pas.
    unsignI,unsignS = getTwoLists(unsigned)#Int,String

    pivotPoint = 4#est aussi le nombre de Int
    entryInts = fill(toIntVerify(entries[:pivotPoint]),unsignI) #fill vérifie aussi si les variables sont en trop grand nombre
    entryStrings = fill(entries[pivotPoint:], unsignS)

    defaultSaveName = "CapitalesSave.csv"#On peut le laisser pour la compréhension...
    infoFileName : str = "Capitales.csv"
    saveFileName : str = None
    spécifications_Str : str = None #Peut-on faire qu'il prenne tous les trucs qui suivent, avec et/ou sans espaces ?
    infoFileName,saveFileName,spécifications_Str = refering(infoFileName,saveFileName,spécifications_Str,l=entryStrings)
    #vérifie que si on a marqué sans valeur, on mette la valeur déjà mise

    spécifications_bool : list [bool]= listBool(spécifications_Str,["r","e","S"])
    saveMode : int = None
    saveType : int = None
    if spécifications_bool[2] :
        saveMode = 1
        saveType = 1
        if (saveFileName is None) : saveFileName = defaultSaveName

    questionNumber : int = 3
    mode : int= 1
    questionNumber,mode,saveMode,saveType = refering(questionNumber,mode,saveMode,saveType,l=entryInts) 
    return infoFileName,saveFileName,spécifications_bool,questionNumber,mode,saveMode,saveType

def parse(text:str) -> tuple[str|None,str,tuple[str,str|None]]|None : 
    """Tansforme un String en tuple contenant les informations du pays.<br>Renvoie None dans le cas de format incorrect et pour chaque manque."""
    info = (text).split(",") # il y a ["country (type)","capital"]
    if len(info) != 2 or (len(text.strip()) < 5): return None #virgule et le reste non vide

    determiner = None
    cap2 = None #NOTE : None prend moins de place...et après on n'a qu'à faire 'is None'
    cap1 = info[1].strip()

    info = info[0].split("(") #on a "country (type)" en ["country","type)"]
    country = info[0].strip()
    if len(info) > 1 :
        determiner = info[1].removesuffix(")")

    if "/" in cap1 :
        caps = cap1.split("/")
        cap1 = caps[0].strip()
        cap2 = caps[1].strip()
        if cap2 == "" :
            cap2 = None
    return (determiner,country,(cap1,cap2)) #HACK : écoute, je voulais faire une classe, mais...

def purify(iList : list[str]) :
    """effacer les objets qui sont issus d'erreur de ligne.
    ~
    Permet de ne pas fausser le nombre pays."""
    pList = []
    for info in iList :
        if info.strip() != "" :
            pList.append(info)
    return pList

def comparateCapital(answer : str,cap : tuple[str]) :
    """Permet de comparer une chaine <i>(une réponse)</i> à un tuple de 2 chaines <i>(capitles)</i>
    ~
    On considère la deuxième vide qu'en cas de None."""
    answer = answer.strip().lower()
    win = (cap[0].lower() == answer)
    if (not win) and (not (cap[1] is None)) :
        win = (cap[1].lower() == answer )
    return win
def capitalAsk (infos : tuple[str,str,tuple]) -> bool:
    """Demande pour une capitale. Renvoie le résultat du test."""
    nameType, country, capitale = infos #the only we to transcript a tuple
    print ("Quelle est le nom de la capitale ", end = "")
    match nameType :
        case "le" : print("du ", end="") #I made for evry case possible, technically
        case "les" :print("des ", end= "")
        case "la" | "l'" :  print("de "+ nameType, end=" ") 
        case None : print("de", end=" ") 
        case _: print("de",nameType, end = " ")
 
    answer = input(country + " ? : ")
    stamement = comparateCapital(answer,capitale)
    if stamement : print("Bonne réponse !")
    elif answer  : print("Mauvaise réponse !") #s'il met rien il a pas tord
    if not stamement or not capitale[1] is None :
        print("La réponse était : '"+capitale[0]+"'",end=" ")
        if not (capitale[1] is None) : print("ou "+"'"+capitale[1]+"'", end="")
        print()

    return stamement

def countryAsk (infos : tuple[str,str,tuple]) -> bool :
    """Demande pour un pays, renvoie le résultat du test."""
    nameType, country, capitale = infos
    print( "Quel est le pays dont la capitale est ",end="")
    if capitale[1] is None :
        print(capitale[0], end="")
    else : 
        print("'"+capitale[0]+"'"+" ou "+"'"+capitale[1]+"'")
    print(" ? :", end= "")
    answer = input()
    statement = True
    if answer.lower().strip() != country.lower().strip() : 
        statement = False
    if statement : print("Bonne réponse !")
    else : #pourquoi afficher si c'est bon ?
        if answer : print("Mauvaise réponse !")
        print("La réponse était :",end="")
        if not (nameType is None) : print(nameType, end=" ") 
        print(country)
    return statement
 
def alternateAsking (infos, n) -> bool:
    """Alterne entre les 2 modes primordiaux de questions."""
    if (n%2) == 0 : return countryAsk(infos)
    else : return capitalAsk(infos)
def randomAltAsk(infos) -> bool :
    """Demande aléatoirement entre les deux modes de question primordiaux."""
    n = randint(0,1)
    if n== 0 : return capitalAsk(infos)
    else : return countryAsk(infos)



def randomAsking(number : int , informations : list, mode : int = 1) -> tuple [int ,list[tuple[int, bool]]] : 
    """Pose un certain nombre de questions, à partir d'une liste. <i>Utilise randInt. </i>
    ~
    Récupère le nombre de questions, les informations sur les pays et, optionellement, le mode de questionnement. 
    Retourne un tuple avec le score et la site des questions passées(en tuple index-résultat)."""
    askWays = (capitalAsk,countryAsk,alternateAsking,randomAltAsk)
    try : 
        ask = askWays[mode - 1]
    except :  
        print("Mode de fonctionnement non reconnu, initialisé à 1. ") #à voir plus tard si jamais on veut redemander
        ask = (askWays[0])
    informations = purify(informations)
    nU = len(informations)
    if nU < number :
        print("\nLe nombre de questions est supérieur au nombre de pays disponibles :",number,"questions pour",nU,"pays disponibles.\n")
        sys.exit()
    usableList = [i for i in range(nU)]
    usedList = []
    score = 0
    n = 0
    while n < number and nU > 0 :
        radex = randint(0, nU - 1) #randomIndex
        index = usableList[radex]
        info = parse(informations[index])
        if not(info is None) :
            if mode != 3 : succeed = ask(info)
            else : succeed = ask(info,n)
            if succeed : score += 1
            usedList.append((index,succeed))
            print()
            n += 1
        usableList.pop(radex) #pour ne pas le retrouver
        nU -= 1
    if n < number : print("\nLa série de questions a été interrompue par manque de pays disponibles.\nUne ou plusieurs erreurs ont dûes être trouvées dans la sauvegarde.\n")#c'est pas censé passer de  base...
    return score, usedList

def resultPrint(usedList : list[tuple[int,bool]],informations: list[tuple]) :
    """Permet de traiter et afficher les résultats obtenus par la fonction <b>randomAsking</b>
    <br>Utilise la fonction parse."""
    for index, succeed in usedList :
        info = parse(informations[index])
        print("Pays :",info[1], end="; ")
        print("Capitale :",info[2][0], end= "")
        if not info[2][1] is None : print(" ~ "+info[2][1],end="")
        print(end="; ")
        print("résultat :", end= " ")
        if succeed : print("-réussi-")
        else : print("-échoué-")


def savingAt(Data : str,Filename :str ,mode : str = "w") -> bool :
    """sauvegarde un ficher à un emplacement, mode écrasement et mode ajout."""
    if not exists(Filename) :
        print("le fichier n'existait pas, mais est en cours de création.")
    try :
        file = open(Filename,mode)
        file.write(Data)
    except :
        print("Quelquechose s'est mal passé lors de la sauvegarde.")
        file.close()
        return False
    else :
        print("Fichier sauvegardé. ")
    file.close()
    return True
def savingIn (data : str,fileName : str = "CapitalesSave.csv", maxTries : int = 5)  :
    """Crée un nouveau fichier qui contient les données envoyées. <br>On rajoute <b>(n)</b> si le nom était déjà utilisé  """
    opened = False
    tries = 1
    name :str = fileName
    while not opened and tries < maxTries:
        tries += 1
        try :
            file = open(name,"x")
            opened = True
        except FileExistsError:
            dname = fileName.split(".") # séparer de l'extension
            name = "".join(dname[:-1]) + "("+ str(tries) + ")" +"." + dname[-1]   
        except Exception as e:
            print("La sauvegarde s'est mal passée. Erreur :"+type(e).__name__)  
            break
        else :
            print("le fichier " + name + " a été créé.")
    if not opened :
        print("Le nombre maximal d'essais de ",maxTries," est dépassé. Abandon de la sauvegarde.")
        return 
    try :
        file.write(data)
        file.close()
    except Exception as e :
        print("La sauvegarde des données s'est mal passée : ",end="")
        print(type(e).__name__)
        return 
 
    
def selecting(resultList : list[tuple[int,bool]] ,informations : list[str], filter : int = 0)->str :
    """Récupère les résutats en fonction d'un filtre : <i><b>Sans filtre, uniquement gagnants, uniquement perdants</b></i>
    <p> Rend un type <b><i>String</i></b>"""
    data = ""
    if filter == 1 :
        for index,result in resultList :
            if result : data += (informations[index]) + "\n"
    elif filter == 2 : 
        for index,result in resultList :
            if not result : data += (informations[index]) + "\n"
    else :
        if filter != 0 : print("Niveau de filtre non reconnu, redéfini à 0")
        for index,result in resultList :
            data += (informations[index]) + "\n"  
    return data


def proposeSaving(results : tuple[int,list], informations : list[tuple],saveType : int|None , saveMode : int|None , saveFileName : str |None ,saving : bool = False ,defaultSaveName = "CapitalesSave.csv") :
    """Une fonction simple qui permet de poser des questions pour la sauvegarde et sauvegarder"""
    if not  saving :
        answer = (input("Veux-tu sauvegader la session ? 1,pass / 0 ")).strip()
        if not answer.isdigit() :
            if len(answer) != 0 :
                print("Format de chiffres non reconnu.")
                return
            else :
                saving = True
        else : saving = int(answer) == 1
    if not saving :
        print("savegarde refusée.")
        return
    
    if saveType is None :
        answer = input("Quelle partie des résultats ?\n 1 = Tout, 2 = réussites, 3 = échecs ? ").strip()
        saveType = 1
        if answer.isdigit() :
            saveType = int(answer)
        elif len(answer) != 0 :
            print("format de chiffre non reconnu.")
            return
    if saveType < 1 or saveType > 4 :
        print("Nombre non attendu. Sauvegarde refusée.")
        return
    
    selection = selecting(results[1],informations,(saveType-1))#HACK : [1] car [0] est le nombre de bonnes réponses...
    selectedData = selection#savingDataEncoding(selection)
    if saveMode is None :
        answer = input("Créer (1) ou utiliser (écrasement : 2, ajout :3) un fichier pour la sauvegarde ? ").strip()
        if answer.isdigit() :
            saveMode = int(answer)
        else :
            if len(answer) != 0 : print("Format de nombre non reconnu. Création d'un nouveau fichier. ")
            saveMode = 1
    if saveMode < 1 or saveMode > 3 :
            print("Valeur de mode de sauvegarde non attendue : Création de fichier choisie par défaut.")
            saveMode = 1

    if saveFileName is None :
        if saveMode == 1 :saveFileName = input("Quel sera son nom ? :").strip()
        else :input("Quel est son nom ? :").strip()
    if len(saveFileName) < 4  :
        saveFileName = defaultSaveName
        if saveFileName != "" :
            print("Nom de fichier trop court. Changé au nom par défaut : "+ saveFileName)
        
    if saveMode == 1 :
        print("création d'un nouveau fichier.")
        savingIn(selectedData, saveFileName)
          
    if saveMode > 1 :
        if saveMode == 2 :
            mode = "a"
            print("Ajout de texte.")
        else : 
            mode = "w"
            print("Écrasement.")
        savingAt(selectedData,saveFileName,mode)
    return

def fileTaker(fileName :str) :
    """respect the <b>D.R.Y.</b> rule"""
    capFile = None
    try :
        capFile = open(fileName, "r", encoding= "utf-8")
    except FileNotFoundError :
        print("Le fichier du nom de '"+fileName+"' n'a pas été trouvé.")
    except Exception as er:
        print("la récupération du fichier",fileName," s'est mal passé. Erreur :", type(er).__name__)
    return capFile


def main() :
    infoFileName,saveFileName,spécifications_bool,questionNumber,mode,saveMode,saveType = useInputs() 
    if infoFileName != "Capitales.csv" : 
        print("Récupère les information à partir du fichier : "+ infoFileName+".")
    capFile = fileTaker(infoFileName)
    if capFile is None :
        sys.exit()
    countriesInfos = (capFile.read().split("\n"))
    capFile.close()
    results = randomAsking(questionNumber, countriesInfos, mode)
    print("Tu as eu un résultat de",results[0],"points.")
    if spécifications_bool[0] : 
        print()
        resultPrint(results[1],countriesInfos)
        print()
    if not spécifications_bool[1] : proposeSaving(results,countriesInfos,saveType,saveMode,saveFileName,spécifications_bool[2]) 
main()
