
class JournalTaches :
    def __enter__(self):
        print("ouverture du fichier ...")
        self.fichier = open("fichier.txt", "a+", encoding="utf-8")
        return self 
    
    def lire(self):
        self.fichier.seek(0)
        contenu = self.fichier.read()
        print(contenu)

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("fermeture du fichier ...")
        self.fichier.close()

    def enregistrer(self, tache: str):
        self.fichier.write(tache+"\n")
    

    
    

    