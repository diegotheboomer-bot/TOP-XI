"""Writes docs/templates/menu.json: a generic demo menu with free Unsplash stock photos (docs/img/stock/NN.webp).

The restaurant name can be swapped in the browser with ?name=..., so one demo works for any restaurant.
Photo numbers match the order of the Unsplash IDs in STOCK below; images were downloaded at 800x600 webp.
"""
import json, os

# Unsplash photo IDs (free Unsplash licence), in the order of the files 00.webp, 01.webp, ...
STOCK = """1504674900247-0877df9cc836 1565299624946-b28f40a0ae38 1568901346375-23c9450c58cd 1546069901-ba9599a7e63c
1512621776951-a57141f2eefd 1540189549336-e6e99c3679fe 1555939594-58d7cb561ad1 1567620905732-2d1ec7ab7445
1484723091739-30a097e8f929 1551782450-a2132b4ba21d 1513104890138-7c749659a591 1574071318508-1cdbab80d002
1621996346565-e3dbc646d9a9 1473093295043-cdd812d0e601 1563379926898-05f4575a45d8 1467003909585-2f8a72700288
1519708227418-c8fd9a32b7a2 1544025162-d76694265947 1600891964092-4316c288032e 1558030006-450675393462
1476224203421-9ac39bcb3327 1551024506-0bccd828d307 1488477181946-6428a0291777 1578985545062-69928b1d9587
1533134242443-d4fd215305ad 1495474472287-4d71bcdd2085 1509042239860-f550ce710b93 1551538827-9c037cb4f32a
1514362545857-3bc16c4c7d1b 1556679343-c7306c1976bc 1523362628745-0c100150b504 1505252585461-04db1eb84625
1510812431401-41d2bd2722f3 1529692236671-f1f6cf9683ba 1504754524776-8f4f37790ca0 1525351484163-7529414344d8
1608039829572-78524f79c4c7 1541519227354-08fa5d50c44d 1559847844-5315695dadae 1534766555764-ce878a5e3a2b
1615141982883-c7ad0e69fd62 1565557623262-b51c2513a641 1559339352-11d035aa65de 1517433670267-08bbd4be890f
1606313564200-e75d5e30476c 1576618148400-f54bed99fcfd 1528735602780-2552fd46c7af 1630384060421-cb20d0e0649d
1573080496219-bb080dd4f877 1572802419224-296b0aeee0d9 1579871494447-9811cf80d66c 1547592180-85f173990554
1607532941433-304659e8198a""".split()


def i(pt, en, price, img=None, desc=("", ""), labels=(), volume=""):
    return {"name": pt, "desc": desc[0], "price": price, "labels": list(labels), "volume": volume,
            "en": {"name": en, "desc": desc[1]}, "img": f"img/stock/{img:02d}.webp" if img is not None else None}


def cat(id, pt, en, items):
    return {"id": id, "name": pt, "en": {"name": en}, "items": items}


def sec(id, pt, en, cats, desc=("", "")):
    return {"id": id, "name": pt, "desc": desc[0], "info": "", "en": {"name": en, "desc": desc[1], "info": ""}, "categories": cats}


R, N = ("recommended",), ("new",)
data = {
    "info": {
        "name": "O Seu Restaurante", "logo": None, "address": "Praia da Rocha, Portimão", "phone": "+351 900 000 000",
        "instagram": "", "maps": "https://maps.google.com/?q=Praia+da+Rocha+Portim%C3%A3o",
        "hours": [["10:00", "23:00"]] * 7,
    },
    "sections": [
        sec("brunch", "Brunch", "Brunch", [
            cat("ovos", "Ovos & Tostas", "Eggs & Toast", [
                i("Ovos Benedict", "Eggs Benedict", 11.5, 36, ("muffin inglês, fiambre, ovos escalfados, molho holandês", "English muffin, ham, poached eggs, hollandaise"), R),
                i("Tosta de Abacate", "Avocado Toast", 9.0, 37, ("pão de fermentação lenta, abacate, ovo cozido, sementes", "sourdough, avocado, soft-boiled egg, seeds")),
                i("Tosta com Ovo Estrelado", "Fried Egg Toast", 7.5, 35, ("pão tostado, ovo estrelado, rúcula, pimenta preta", "toasted bread, fried egg, rocket, black pepper")),
                i("Tosta Mista", "Ham & Cheese Toastie", 5.5, 46, ("pão de forma, fiambre, queijo, molhos à escolha", "sandwich bread, ham, cheese, choice of sauces")),
            ]),
            cat("doce", "Doce", "Sweet", [
                i("Panquecas com Banana", "Banana Pancakes", 9.5, 7, ("panquecas caseiras, banana, xarope de ácer", "homemade pancakes, banana, maple syrup"), R),
                i("Rabanadas com Frutos Vermelhos", "French Toast with Berries", 10.0, 8, ("brioche, mirtilos, banana, açúcar em pó", "brioche, blueberries, banana, icing sugar"), N),
            ]),
        ]),
        sec("menu", "Menu", "Menu", [
            cat("saladas", "Saladas & Bowls", "Salads & Bowls", [
                i("Poke Bowl", "Poke Bowl", 13.5, 3, ("arroz, salmão, milho, pepino, couve roxa, edamame", "rice, salmon, corn, cucumber, red cabbage, edamame"), R),
                i("Bowl Vegetariano", "Veggie Bowl", 12.0, 4, ("grão, abacate, batata-doce, tomate cherry, rabanete", "chickpeas, avocado, sweet potato, cherry tomatoes, radish")),
                i("Salada de Quinoa", "Quinoa Salad", 11.0, 51, ("quinoa, feijão-verde, tomate, ervas frescas", "quinoa, green beans, tomato, fresh herbs")),
                i("Salada da Casa", "House Salad", 8.5, 52, ("alfaces, tomate, cebola roxa, vinagrete", "lettuce, tomato, red onion, vinaigrette")),
            ]),
            cat("hamburgueres", "Hambúrgueres", "Burgers", [
                i("Cheeseburger Clássico", "Classic Cheeseburger", 12.5, 2, ("carne de novilho, cheddar, alface, tomate, molho da casa", "beef patty, cheddar, lettuce, tomato, house sauce"), R),
                i("Burger com Batatas", "Burger & Fries", 14.0, 9, ("carne de novilho, alface, tomate, batatas fritas", "beef patty, lettuce, tomato, fries")),
                i("Double Smash", "Double Smash", 15.5, 49, ("duas carnes, cheddar derretido, cebola, picles", "two patties, melted cheddar, onion, pickles"), N),
            ]),
            cat("pizzas", "Pizzas", "Pizzas", [
                i("Margherita", "Margherita", 10.0, 11, ("tomate, mozzarella fior di latte, manjericão", "tomato, fior di latte mozzarella, basil"), R),
                i("Frango BBQ", "BBQ Chicken", 13.0, 1, ("frango, cebola roxa, molho barbecue, mozzarella", "chicken, red onion, barbecue sauce, mozzarella")),
                i("Quatro Queijos", "Four Cheese", 12.5, 10, ("mozzarella, gorgonzola, parmesão, queijo de cabra", "mozzarella, gorgonzola, parmesan, goat cheese")),
            ]),
            cat("massas", "Massas", "Pasta", [
                i("Penne à Bolonhesa", "Penne Bolognese", 12.0, 12, ("penne, ragu de carne, parmesão", "penne, beef ragù, parmesan")),
                i("Esparguete com Camarão", "Shrimp Spaghetti", 15.0, 14, ("esparguete, camarão, tomate cherry, alho, salsa", "spaghetti, shrimp, cherry tomatoes, garlic, parsley"), R),
                i("Farfalle ao Pesto", "Pesto Farfalle", 11.5, 13, ("farfalle, pesto de manjericão, tomate cherry", "farfalle, basil pesto, cherry tomatoes")),
            ]),
            cat("peixe", "Peixe & Marisco", "Fish & Seafood", [
                i("Salmão Grelhado", "Grilled Salmon", 17.5, 16, ("lombo de salmão, legumes salteados, limão", "salmon fillet, sautéed vegetables, lemon"), R),
                i("Salmão com Salsa de Pepino", "Salmon with Cucumber Salsa", 18.5, 15, ("salmão, salsa de pepino e maçã, molho de manteiga", "salmon, cucumber and apple salsa, butter sauce")),
                i("Caril de Camarão", "Shrimp Curry", 16.0, 38, ("camarão, molho de caril, arroz basmati, coentros", "shrimp, curry sauce, basmati rice, coriander")),
            ]),
            cat("carne", "Carne", "Meat", [
                i("Bife com Batatas Fritas", "Steak & Fries", 18.0, 18, ("bife do lombo, batatas fritas, manteiga de ervas", "sirloin steak, fries, herb butter"), R),
                i("Picanha Grelhada", "Grilled Picanha", 19.5, 19, ("picanha fatiada, sal grosso, acompanhamento à escolha", "sliced picanha, rock salt, side of choice")),
                i("Entrecôte", "Ribeye", 22.0, 33, ("entrecôte maturado, molho de pimenta", "aged ribeye, pepper sauce")),
                i("Espetadas Mistas", "Mixed Skewers", 16.5, 6, ("frango e porco, legumes grelhados, molhos", "chicken and pork, grilled vegetables, sauces")),
                i("Costeletas BBQ", "BBQ Ribs", 17.0, 17, ("costeletas de porco, molho barbecue, salada", "pork ribs, barbecue sauce, salad"), N),
            ]),
            cat("acompanhamentos", "Acompanhamentos", "Sides", [
                i("Batatas Fritas", "Fries", 3.5, 47),
                i("Batatas com Parmesão e Trufa", "Parmesan Truffle Fries", 5.5, 48),
            ]),
        ]),
        sec("sobremesas", "Sobremesas", "Desserts", [
            cat("doces", "Sobremesas", "Desserts", [
                i("Bolo de Chocolate", "Chocolate Cake", 5.5, 23, ("bolo húmido de chocolate, ganache", "moist chocolate cake, ganache"), R),
                i("Cheesecake de Mirtilo", "Blueberry Cheesecake", 6.0, 24, ("base de bolacha, creme de queijo, mirtilos", "biscuit base, cream cheese, blueberries")),
                i("Panna Cotta com Morango", "Strawberry Panna Cotta", 5.0, 22),
                i("Tarte de Chocolate e Café", "Chocolate Coffee Tart", 6.0, 39),
                i("Brownie", "Brownie", 4.5, 44, ("brownie de chocolate negro", "dark chocolate brownie")),
                i("Gelado com Caramelo", "Ice Cream with Caramel", 5.0, 21, ("gelado de baunilha, caramelo salgado", "vanilla ice cream, salted caramel"), N),
            ]),
        ]),
        sec("bebidas", "Bebidas", "Drinks", [
            cat("cafe", "Café", "Coffee", [
                i("Expresso", "Espresso", 1.2), i("Galão", "Latte", 2.2, 26), i("Cappuccino", "Cappuccino", 2.8, 25), i("Chá", "Tea", 1.8),
            ]),
            cat("cocktails", "Cocktails", "Cocktails", [
                i("Mojito", "Mojito", 7.5, 27, ("rum, hortelã, lima, soda", "rum, mint, lime, soda"), R),
                i("Cocktail da Casa", "House Cocktail", 8.5, 28, ("whisky, laranja, alecrim", "whisky, orange, rosemary")),
            ]),
            cat("sem-alcool", "Sem Álcool", "Soft Drinks", [
                i("Chá Gelado Caseiro", "Homemade Iced Tea", 3.5, 29),
                i("Batidos", "Milkshakes", 5.0, 31, ("morango, banana ou chocolate", "strawberry, banana or chocolate")),
                i("Água", "Water", 1.5, volume="50 cl"),
                i("Refrigerantes", "Soft Drinks", 2.5, volume="33 cl"),
            ]),
            cat("vinhos", "Vinhos", "Wine", [
                i("Vinho Tinto da Casa", "House Red Wine", 4.0, 32, volume="copo / glass"),
                i("Vinho Branco da Casa", "House White Wine", 4.0, volume="copo / glass"),
                i("Vinho Verde", "Vinho Verde", 16.0, volume="75 cl"),
            ]),
        ]),
    ],
}

root = os.path.join(os.path.dirname(__file__), "..", "..", "docs")
used = {x["img"] for s in data["sections"] for c in s["categories"] for x in c["items"] if x["img"]}
for f in sorted(os.listdir(os.path.join(root, "img", "stock"))):
    if f"img/stock/{f}" not in used:
        os.remove(os.path.join(root, "img", "stock", f))
json.dump(data, open(os.path.join(root, "templates", "menu.json"), "w"), ensure_ascii=False, indent=1)
print(len(used), "photos used")
