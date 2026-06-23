"""
Asset Databases for DA DRIP Visualizer v4.2

Contains all asset databases: Vehicles, Paints, Wheels, Streetwear, Animals, Locations
"""

import random
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, field


# =============================================================================
# VEHICLE DATABASE
# =============================================================================

@dataclass
class Vehicle:
    """Represents a vehicle with category, name, year, and era"""
    name: str
    category: str
    year: Optional[int] = None
    era: Optional[str] = None
    
    def __str__(self) -> str:
        if self.year:
            return f"{self.year} {self.name}"
        return self.name


# Vintage American Muscle (1960-1974)
VINTAGE_MUSCLE = [
    Vehicle("Chevrolet Camaro SS", "Vintage American Muscle", 1967, "1960-1974"),
    Vehicle("Chevrolet Chevelle SS", "Vintage American Muscle", 1970, "1960-1974"),
    Vehicle("Dodge Charger R/T", "Vintage American Muscle", 1969, "1960-1974"),
    Vehicle("Plymouth Hemi 'Cuda", "Vintage American Muscle", 1970, "1960-1974"),
    Vehicle("Ford Mustang Mach 1", "Vintage American Muscle", 1970, "1960-1974"),
    Vehicle("Pontiac GTO", "Vintage American Muscle", 1964, "1960-1974"),
    Vehicle("Oldsmobile 442", "Vintage American Muscle", 1970, "1960-1974"),
    Vehicle("Buick GSX", "Vintage American Muscle", 1970, "1960-1974"),
    Vehicle("AMC Rebel Machine", "Vintage American Muscle", 1970, "1960-1974"),
    Vehicle("Shelby GT500", "Vintage American Muscle", 1967, "1960-1974"),
]

# Modern Performance Muscle (2015-2026)
MODERN_MUSCLE = [
    Vehicle("Dodge Challenger SRT Hellcat", "Modern Performance Muscle", 2023, "2015-2026"),
    Vehicle("Dodge Challenger SRT Demon 170", "Modern Performance Muscle", 2023, "2015-2026"),
    Vehicle("Ford Mustang GTD", "Modern Performance Muscle", 2024, "2015-2026"),
    Vehicle("Ford Mustang Shelby GT500", "Modern Performance Muscle", 2020, "2015-2026"),
    Vehicle("Chevrolet Corvette Z06", "Modern Performance Muscle", 2025, "2015-2026"),
    Vehicle("Chevrolet Camaro ZL1", "Modern Performance Muscle", 2023, "2015-2026"),
    Vehicle("Dodge Charger SRT Hellcat Redeye", "Modern Performance Muscle", 2023, "2015-2026"),
]

# Luxury Sports Cars
LUXURY_SPORTS = [
    Vehicle("Ferrari 296 GTB", "Luxury Sports Cars", 2025),
    Vehicle("Lamborghini Revuelto", "Luxury Sports Cars", 2024),
    Vehicle("Porsche 911 GT3 RS", "Luxury Sports Cars", 2023),
    Vehicle("Ferrari SF90 Stradale", "Luxury Sports Cars", 2022),
    Vehicle("Lamborghini Huracan STO", "Luxury Sports Cars", 2021),
    Vehicle("McLaren 720S", "Luxury Sports Cars", 2020),
    Vehicle("Aston Martin DBS Superleggera", "Luxury Sports Cars", 2021),
    Vehicle("Rolls-Royce Wraith", "Luxury Sports Cars", 2023),
    Vehicle("Bentley Continental GT", "Luxury Sports Cars", 2024),
]

# Trucks & Vintage SUVs
TRUCKS_VINTAGE_SUVS = [
    Vehicle("Chevrolet C1500 454 SS", "Trucks & Vintage SUVs", 1990),
    Vehicle("Ram 1500 TRX", "Trucks & Vintage SUVs", 2024),
    Vehicle("Chevrolet K5 Blazer", "Trucks & Vintage SUVs", 1972),
    Vehicle("Ford F-150 Raptor R", "Trucks & Vintage SUVs", 2024),
    Vehicle("GMC Sierra Denali", "Trucks & Vintage SUVs", 2025),
    Vehicle("Toyota Tacoma TRD Pro", "Trucks & Vintage SUVs", 2024),
]

# Collectible SUVs & Off-Road
COLLECTIBLE_SUVS = [
    Vehicle("Ford Bronco", "Collectible SUVs & Off-Road", 1966, "1966-1977"),
    Vehicle("Ford Bronco Raptor", "Collectible SUVs & Off-Road", 2025),
    Vehicle("Chevrolet K5 Blazer", "Collectible SUVs & Off-Road", 1969, "1969-1991"),
    Vehicle("Jeep Wrangler Rubicon", "Collectible SUVs & Off-Road", 2024),
    Vehicle("Land Rover Defender", "Collectible SUVs & Off-Road", 2024),
    Vehicle("Mercedes-Benz G-Wagon", "Collectible SUVs & Off-Road", 2024),
]

# Harley-Davidson Motorcycles
HARLEY_MOTORCYCLES = [
    Vehicle("Knucklehead", "Harley-Davidson Motorcycles"),
    Vehicle("Hydra-Glide", "Harley-Davidson Motorcycles"),
    Vehicle("Sportster", "Harley-Davidson Motorcycles"),
    Vehicle("V-Rod", "Harley-Davidson Motorcycles"),
    Vehicle("LiveWire", "Harley-Davidson Motorcycles"),
    Vehicle("Fat Boy", "Harley-Davidson Motorcycles"),
    Vehicle("Street Glide", "Harley-Davidson Motorcycles"),
    Vehicle("Road King", "Harley-Davidson Motorcycles"),
]

# All Vehicles
VEHICLES: Dict[str, List[Vehicle]] = {
    "Vintage American Muscle (1960-1974)": VINTAGE_MUSCLE,
    "Modern Performance Muscle (2015-2026)": MODERN_MUSCLE,
    "Luxury Sports Cars": LUXURY_SPORTS,
    "Trucks & Vintage SUVs": TRUCKS_VINTAGE_SUVS,
    "Collectible SUVs & Off-Road": COLLECTIBLE_SUVS,
    "Harley-Davidson Motorcycles": HARLEY_MOTORCYCLES,
}

# Flattened list of all vehicles
ALL_VEHICLES: List[Vehicle] = []
for category_vehicles in VEHICLES.values():
    ALL_VEHICLES.extend(category_vehicles)


# =============================================================================
# PAINT & WRAP DATABASE
# =============================================================================

@dataclass
class Paint:
    """Represents a paint color or wrap finish"""
    name: str
    brand: str
    category: str  # color or finish
    
    def __str__(self) -> str:
        if self.brand != "Generic":
            return f"{self.brand} {self.name}"
        return self.name


# House of Kolor Colors
HOK_COLORS = [
    Paint("Solar Gold", "House of Kolor", "color"),
    Paint("Orion Silver", "House of Kolor", "color"),
    Paint("Stratto Blue", "House of Kolor", "color"),
    Paint("Tangerine", "House of Kolor", "color"),
    Paint("Lime Time", "House of Kolor", "color"),
    Paint("Brandywine", "House of Kolor", "color"),
]

# Other Brand Colors
OTHER_COLORS = [
    Paint("Plum Crazy", "Dodge", "color"),
    Paint("Rosso Corsa", "Ferrari", "color"),
    Paint("Giallo Modena", "Ferrari", "color"),
    Paint("Arancio", "Lamborghini", "color"),
    Paint("Viola Micalizzato", "Lamborghini", "color"),
    Paint("GT350 Heritage Green", "Ford", "color"),
    Paint("Grabber Blue", "Ford", "color"),
    Paint("Bali Blue", "Chevrolet", "color"),
]

# Finishes
FINISHES = [
    Paint("Matte Black", "Generic", "finish"),
    Paint("Gloss White", "Generic", "finish"),
    Paint("Satin Bronze", "Generic", "finish"),
    Paint("Carbon Fiber Texture", "Generic", "finish"),
    Paint("Brushed Aluminum", "Generic", "finish"),
    Paint("Chrome Mirror", "Generic", "finish"),
    Paint("Color-Shifting Chameleon", "Generic", "finish"),
    Paint("Holographic Flakes", "3M", "finish"),
    Paint("Satin Clear", "PPG", "finish"),
    Paint("Metallic Flake", "BASF", "finish"),
]

PAINTS: Dict[str, List[Paint]] = {
    "House of Kolor": HOK_COLORS,
    "Brand Colors": OTHER_COLORS,
    "Finishes": FINISHES,
}

ALL_PAINTS: List[Paint] = []
for category_paints in PAINTS.values():
    ALL_PAINTS.extend(category_paints)


# =============================================================================
# WHEELS & RIMS DATABASE
# =============================================================================

@dataclass
class Wheel:
    """Represents a wheel/rim model"""
    name: str
    category: str  # Performance Street or Heavy Duty Truck
    size: Optional[str] = None
    
    def __str__(self) -> str:
        if self.size:
            return f"{self.name} {self.size}"
        return self.name


# Performance Street Wheels
PERFORMANCE_STREET = [
    Wheel("American Racing Torq Thrust", "Performance Street", "17-20 inch"),
    Wheel("Vossen HF-5", "Performance Street", "20-24 inch"),
    Wheel("BBS Super RS", "Performance Street", "18-20 inch"),
    Wheel("Enkei RS05RR", "Performance Street", "18-20 inch"),
    Wheel("WORK Emotion CR Kiwami", "Performance Street", "18-20 inch"),
    Wheel("Forgiato Maglia", "Performance Street", "20-24 inch"),
    Wheel("HRE P101", "Performance Street", "18-22 inch"),
    Wheel("OZ Racing Leggera HLT", "Performance Street", "18-20 inch"),
]

# Heavy Duty Truck Wheels
HEAVY_DUTY_TRUCK = [
    Wheel("TIS 544BM", "Heavy Duty Truck", "20-24 inch"),
    Wheel("Fuel Off-Road Maverick", "Heavy Duty Truck", "20-24 inch"),
    Wheel("Method Race Wheels MR316", "Heavy Duty Truck", "17-20 inch"),
    Wheel("Black Rhino Warlord", "Heavy Duty Truck", "20-24 inch"),
    Wheel("KMC XD Series", "Heavy Duty Truck", "20-24 inch"),
    Wheel("Hostile Off-Road", "Heavy Duty Truck", "20-24 inch"),
]

WHEELS: Dict[str, List[Wheel]] = {
    "Performance Street": PERFORMANCE_STREET,
    "Heavy Duty Truck": HEAVY_DUTY_TRUCK,
}

ALL_WHEELS: List[Wheel] = []
for category_wheels in WHEELS.values():
    ALL_WHEELS.extend(category_wheels)


# =============================================================================
# STREETWEAR DATABASE
# =============================================================================

@dataclass
class StreetwearItem:
    """Represents a streetwear clothing or accessory item"""
    name: str
    category: str  # tops, bottoms, footwear, jewelry
    brand: str
    
    def __str__(self) -> str:
        return f"{self.brand} {self.name}"


# Tops
TOPS = [
    StreetwearItem("box-logo heavyweight pullover hoodie", "tops", "Supreme"),
    StreetwearItem("1st Camo shark hoodie", "tops", "BAPE"),
    StreetwearItem("Detroit canvas rugged work jacket", "tops", "Carhartt"),
    StreetwearItem("premium athletic tracksuit jacket", "tops", "Gucci"),
    StreetwearItem("8-Ball fleece hoodie", "tops", "Stüssy"),
    StreetwearItem("Tri-Ferg hoodie", "tops", "Palace"),
    StreetwearItem("diagonal stripe oversized hoodie", "tops", "Off-White"),
    StreetwearItem("classic logo crewneck", "tops", "Tommy Hilfiger"),
    StreetwearItem("vintage band tee", "tops", "Vintage"),
    StreetwearItem("graphic print t-shirt", "tops", "Supreme"),
]

# Bottoms
BOTTOMS = [
    StreetwearItem("874 work pants", "bottoms", "Dickies"),
    StreetwearItem("GORE-TEX cargo pants", "bottoms", "Nike"),
    StreetwearItem("tracksuit pants", "bottoms", "Gucci"),
    StreetwearItem("B130 duck pants", "bottoms", "Carhartt"),
    StreetwearItem("tapered fit cargo pants", "bottoms", "Stüssy"),
    StreetwearItem("re-edition nylon cargo pants", "bottoms", "Prada"),
    StreetwearItem("slim fit jeans", "bottoms", "Levi's"),
    StreetwearItem("jogger pants", "bottoms", "Fear of God"),
]

# Footwear
FOOTWEAR = [
    StreetwearItem("Air Jordan 1 Retro High OG 'Bred'", "footwear", "Nike"),
    StreetwearItem("Air Max 95 Neon", "footwear", "Nike"),
    StreetwearItem("Yeezy Boost 350 V2 Zebra", "footwear", "Adidas"),
    StreetwearItem("550", "footwear", "New Balance"),
    StreetwearItem("Dunk Low SB Panda", "footwear", "Nike"),
    StreetwearItem("Triple S chunky sneakers", "footwear", "Balenciaga"),
    StreetwearItem("6-Inch Premium Waterproof Boots", "footwear", "Timberland"),
    StreetwearItem("Court Legacy", "footwear", "Nike"),
]

# Jewelry (also used in Jewelry Layering Engine)
JEWELRY_ITEMS = [
    StreetwearItem("Cuban link chain", "jewelry", "Generic"),
    StreetwearItem("Chino link chain", "jewelry", "Generic"),
    StreetwearItem("Franco link chain", "jewelry", "Generic"),
    StreetwearItem("Rope chain", "jewelry", "Generic"),
    StreetwearItem("Day-Date watch", "jewelry", "Rolex"),
    StreetwearItem("Love bracelet", "jewelry", "Cartier"),
    StreetwearItem("GG belt", "jewelry", "Gucci"),
    StreetwearItem("Five Time Zone watch", "jewelry", "Jacob & Co."),
]

STREETWEAR: Dict[str, List[StreetwearItem]] = {
    "Tops": TOPS,
    "Bottoms": BOTTOMS,
    "Footwear": FOOTWEAR,
    "Jewelry": JEWELRY_ITEMS,
}

ALL_STREETWEAR: List[StreetwearItem] = []
for category_items in STREETWEAR.values():
    ALL_STREETWEAR.extend(category_items)


# =============================================================================
# ANIMAL ASSETS DATABASE
# =============================================================================

@dataclass
class Animal:
    """Represents an animal asset with valid poses"""
    name: str
    valid_poses: List[str] = field(default_factory=list)
    
    def __str__(self) -> str:
        return self.name


ANIMALS_LIST = [
    Animal("Grizzly bear", ["Throne", "Street", "Warehouse"]),
    Animal("Cane Corso", ["Street", "Warehouse", "Lounge"]),
    Animal("White tiger", ["Throne", "Street", "Warehouse", "Lounge", "Runway"]),
    Animal("Albino python", ["Street", "Warehouse", "Lounge"]),
    Animal("Raven", ["Street", "Warehouse", "Lounge"]),
    Animal("White wolf", ["Throne", "Street", "Warehouse", "Lounge", "Runway"]),
    Animal("Kentucky wildcats", ["Lounge"]),
]

ANIMALS: Dict[str, Animal] = {animal.name: animal for animal in ANIMALS_LIST}


# =============================================================================
# LOCATIONS DATABASE
# =============================================================================

LOCATIONS_LIST = [
    "Abandoned warehouse",
    "Luxury penthouse",
    "Kentucky backroad",
    "Mountain pass",
    "Coastal road",
    "Cyberpunk alley",
    "Surreal dreamscape",
    "Trailer park",
    "Urban street",
    "Desert highway",
    "Forest clearing",
    "Rooftop",
    "Underground garage",
    "Neon cityscape",
    "Industrial yard",
]

LOCATIONS: List[str] = LOCATIONS_LIST


# =============================================================================
# RANDOM SELECTION FUNCTIONS
# =============================================================================

def get_random_vehicle(category: Optional[str] = None) -> Vehicle:
    """Get a random vehicle, optionally from a specific category"""
    if category and category in VEHICLES:
        return random.choice(VEHICLES[category])
    return random.choice(ALL_VEHICLES)


def get_random_paint(category: Optional[str] = None) -> Paint:
    """Get a random paint, optionally from a specific category"""
    if category and category in PAINTS:
        return random.choice(PAINTS[category])
    return random.choice(ALL_PAINTS)


def get_random_wheels(category: Optional[str] = None) -> Wheel:
    """Get a random wheel, optionally from a specific category"""
    if category and category in WHEELS:
        return random.choice(WHEELS[category])
    return random.choice(ALL_WHEELS)


def get_random_streetwear(category: Optional[str] = None) -> StreetwearItem:
    """Get a random streetwear item, optionally from a specific category"""
    if category and category in STREETWEAR:
        return random.choice(STREETWEAR[category])
    return random.choice(ALL_STREETWEAR)


def get_random_animal() -> Animal:
    """Get a random animal"""
    return random.choice(ANIMALS_LIST)


def get_random_location() -> str:
    """Get a random location"""
    return random.choice(LOCATIONS)


# =============================================================================
# COLOR CLASSIFICATION FOR COLOR POP LOGIC
# =============================================================================

DARK_COLORS = ["black", "dark", "navy", "charcoal", "onyx", "ebony"]
LIGHT_COLORS = ["white", "cream", "ivory", "beige", "off-white", "light"]
BRIGHT_COLORS = ["gold", "silver", "chrome", "solar", "mirror", "holographic"]
DEEP_COLORS = ["matte black", "plum crazy", "deep bronze", "burgundy"]


def classify_color(color_name: str) -> str:
    """Classify a color as dark, light, bright, or colorful"""
    color_lower = color_name.lower()
    
    for dark in DARK_COLORS:
        if dark in color_lower:
            return "dark"
    
    for light in LIGHT_COLORS:
        if light in color_lower:
            return "light"
    
    for bright in BRIGHT_COLORS:
        if bright in color_lower:
            return "bright"
    
    # Check for metallic/bright finishes
    if any(word in color_lower for word in ["gold", "silver", "chrome", "mirror", "holographic", "flake"]):
        return "bright"
    
    return "colorful"
