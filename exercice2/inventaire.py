
from Article import Article

article1 = Article("article1", 100, "reference1", 100)
article2 = Article("article2", 70, "reference2", 200)
article3 = Article("article3", 10, "reference3", 300)

articles = [article1,article2,article3]

total = sum(a.valeur_stock() for a in articles)

print(article1)
print(article2)  
print(article3)
print(f"Valeur d’inventaire : {total:.2f} €")