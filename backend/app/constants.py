"""
Constantes y datos estáticos para el sistema de planes de nutrición BARF
"""

# Razas caninas comunes
RAZAS_CANINAS = [
    "Mestizo",
    "Labrador Retriever",
    "Golden Retriever",
    "Pastor Alemán",
    "Bulldog Francés",
    "Bulldog Inglés",
    "Beagle",
    "Poodle",
    "Rottweiler",
    "Yorkshire Terrier",
    "Boxer",
    "Dachshund",
    "Siberian Husky",
    "Great Dane",
    "Doberman Pinscher",
    "Shih Tzu",
    "Chihuahua",
    "Border Collie",
    "Australian Shepherd",
    "Cocker Spaniel",
    "Pomeranian",
    "Boston Terrier",
    "Havanese",
    "Maltese",
    "Bichon Frise",
    "Cavalier King Charles Spaniel",
    "Shetland Sheepdog",
    "Basset Hound",
    "Mastiff",
    "Saint Bernard",
    "Bernese Mountain Dog",
    "Newfoundland",
    "Akita",
    "Shiba Inu",
    "Chow Chow",
    "Dalmatian",
    "Weimaraner",
    "Vizsla",
    "Rhodesian Ridgeback",
    "Bull Terrier",
    "Staffordshire Bull Terrier",
    "American Pit Bull Terrier",
    "Jack Russell Terrier",
    "West Highland White Terrier",
    "Scottish Terrier",
    "Airedale Terrier",
    "Irish Setter",
    "English Setter",
    "Pointer",
    "Brittany",
    "English Springer Spaniel",
]

# Razas felinas comunes
RAZAS_FELINAS = [
    "Mestizo",
    "Persa",
    "Maine Coon",
    "British Shorthair",
    "Ragdoll",
    "Bengal",
    "Siamese",
    "American Shorthair",
    "Abyssinian",
    "Russian Blue",
    "Scottish Fold",
    "Sphynx",
    "Norwegian Forest Cat",
    "Turkish Angora",
    "Oriental Shorthair",
    "Devon Rex",
    "Cornish Rex",
    "Himalayan",
    "Exotic Shorthair",
    "Birman",
    "Chartreux",
    "Somali",
    "Tonkinese",
    "Burmese",
    "Egyptian Mau",
    "Manx",
    "Japanese Bobtail",
    "Turkish Van",
    "American Curl",
    "Selkirk Rex",
]

# Patologías disponibles con sus ajustes nutricionales
PATOLOGIAS = {
    "Artrosis": {
        "ajuste": "antiinflamatorio",
        "suplementos": ["Omega-3", "Glucosamina", "Condroitina"],
        "reduccion_grasas": False,
    },
    "Cáncer": {
        "ajuste": "cetogenico",
        "suplementos": ["Omega-3", "Antioxidantes"],
        "max_carbohidratos": 5.0,  # porcentaje
        "reduccion_grasas": False,
    },
    "Diabetes": {
        "ajuste": "bajo_carbohidratos",
        "suplementos": ["Cromo", "Fibra"],
        "max_carbohidratos": 10.0,
        "reduccion_grasas": False,
    },
    "Displasia": {
        "ajuste": "control_peso",
        "suplementos": ["Glucosamina", "Condroitina", "MSM"],
        "reduccion_grasas": True,
    },
    "Enfermedad Cardíaca": {
        "ajuste": "bajo_sodio",
        "suplementos": ["Taurina", "Carnitina", "CoQ10"],
        "reduccion_grasas": True,
    },
    "Enfermedad Digestiva": {
        "ajuste": "digestible",
        "suplementos": ["Probióticos", "Enzimas digestivas"],
        "reduccion_grasas": True,
    },
    "Enfermedad Hepática": {
        "ajuste": "bajo_proteina",
        "suplementos": ["S-adenosilmetionina (SAMe)", "Ácido ursodesoxicólico"],
        "reduccion_grasas": True,
    },
    "Enfermedad Renal": {
        "ajuste": "bajo_fosforo",
        "suplementos": ["Omega-3", "Vitamina B"],
        "max_fosforo_ms": 0.5,  # porcentaje en materia seca
        "reduccion_grasas": False,
    },
    "Epilepsia": {
        "ajuste": "cetogenico",
        "suplementos": ["Taurina", "Magnesio"],
        "reduccion_grasas": False,
    },
    "Hipotiroidismo": {
        "ajuste": "control_peso",
        "suplementos": ["Yodo", "Selenio"],
        "reduccion_grasas": True,
    },
    "Pancreatitis": {
        "ajuste": "bajo_grasas",
        "suplementos": ["Enzimas pancreáticas"],
        "reduccion_grasas": True,
        "max_grasas": 10.0,  # porcentaje
    },
    "Problemas Dérmicos": {
        "ajuste": "antiinflamatorio",
        "suplementos": ["Omega-3", "Zinc", "Biotina"],
        "reduccion_grasas": False,
    },
}

# Lista de patologías para el frontend
LISTA_PATOLOGIAS = list(PATOLOGIAS.keys())

# Ingredientes disponibles por categoría
CARNES = [
    "Pollo",
    "Pavo",
    "Res",
    "Cordero",
    "Cerdo",
    "Conejo",
    "Venado",
    "Pato",
]

FRUTAS = [
    "Manzana",
    "Pera",
    "Plátano",
    "Arándanos",
    "Fresas",
    "Mango",
    "Papaya",
    "Melón",
    "Sandía",
    "Piña",
]

VEGETALES = [
    "Zanahoria",
    "Calabaza",
    "Calabacín",
    "Espinaca",
    "Brócoli",
    "Coliflor",
    "Judías verdes",
    "Pepino",
    "Lechuga",
    "Apio",
]

# Ratios nutricionales base BARF (Billinghurst)
RATIOS_BARF = {
    "huesos_carnosos": 0.60,  # 60% Huesos carnosos molidos
    "carne_magra": 0.20,      # 20% Carne magra
    "vísceras": 0.10,         # 10% Vísceras (5% hígado)
    "vegetales_frutas": 0.10, # 10% Fruta/Verdura
}

# Distribución de vísceras (del 10% total)
DISTRIBUCION_VISCERAS = {
    "higado": 0.50,      # 50% del total de vísceras = 5% del total
    "riñon": 0.25,      # 25% del total de vísceras = 2.5% del total
    "corazon": 0.15,    # 15% del total de vísceras = 1.5% del total
    "otras": 0.10,      # 10% del total de vísceras = 1% del total
}

# Sustitutos para alergias (manteniendo categoría nutricional)
SUSTITUTOS_CARNES = {
    "Pollo": ["Pavo", "Conejo"],
    "Pavo": ["Pollo", "Conejo"],
    "Res": ["Cordero", "Venado"],
    "Cordero": ["Res", "Venado"],
    "Cerdo": ["Pollo", "Pavo"],
    "Conejo": ["Pollo", "Pavo"],
    "Venado": ["Res", "Cordero"],
    "Pato": ["Pollo", "Pavo"],
}

SUSTITUTOS_FRUTAS = {
    "Manzana": ["Pera", "Arándanos"],
    "Pera": ["Manzana", "Arándanos"],
    "Plátano": ["Mango", "Papaya"],
    "Arándanos": ["Fresas", "Manzana"],
    "Fresas": ["Arándanos", "Manzana"],
    "Mango": ["Papaya", "Plátano"],
    "Papaya": ["Mango", "Plátano"],
    "Melón": ["Sandía", "Pepino"],
    "Sandía": ["Melón", "Pepino"],
    "Piña": ["Mango", "Papaya"],
}

SUSTITUTOS_VEGETALES = {
    "Zanahoria": ["Calabaza", "Calabacín"],
    "Calabaza": ["Zanahoria", "Calabacín"],
    "Calabacín": ["Calabaza", "Zanahoria"],
    "Espinaca": ["Brócoli", "Coliflor"],
    "Brócoli": ["Coliflor", "Espinaca"],
    "Coliflor": ["Brócoli", "Espinaca"],
    "Judías verdes": ["Pepino", "Calabacín"],
    "Pepino": ["Calabacín", "Judías verdes"],
    "Lechuga": ["Espinaca", "Apio"],
    "Apio": ["Pepino", "Lechuga"],
}
