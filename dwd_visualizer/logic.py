"""
Logic Systems for DA DRIP Visualizer v4.2

Implements all 9 logic systems:
1. Character Lock
2. Random Drip Mode
3. Color Pop Logic™
4. DWD Emblem System
5. Jewelry Layering Engine
6. Animal Assets Logic
7. Lock Logic
8. Step-Back Logic™
9. Clean Canvas Logic™
"""

import random
import uuid
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum

from .assets import (
    StreetwearItem, Animal, Paint, Vehicle, Wheel, ANIMALS_LIST,
    get_random_streetwear, classify_color, DARK_COLORS, LIGHT_COLORS,
    BRIGHT_COLORS, DEEP_COLORS
)


# =============================================================================
# 1. CHARACTER LOCK SYSTEM
# =============================================================================

class Sex(Enum):
    MALE = "Male"
    FEMALE = "Female"
    ANDROGYNOUS = "Androgynous"


class BodyStyle(Enum):
    ATHLETIC = "Athletic"
    STOCKY = "Stocky"
    SLIM = "Slim"
    CURVY = "Curvy"
    MUSCULAR = "Muscular"
    AVERAGE = "Average"


class Hairstyle(Enum):
    BUZZ_CUT = "Buzz cut"
    HIGH_TOP_FADE = "High-top fade"
    LONG_BRAIDS = "Long braids"
    UNDERCUT = "Undercut"
    AFRO = "Afro"
    BALD = "Bald"
    LONG_HAIR = "Long hair"
    SHORT_HAIR = "Short hair"
    DREADLOCKS = "Dreadlocks"
    PONYTAIL = "Ponytail"


class SkinTone(Enum):
    PORCELAIN = "Porcelain"
    DEEP_BRONZE = "Deep bronze"
    CARAMEL = "Caramel"
    OLIVE = "Olive"
    PALE = "Pale"
    DARK = "Dark"
    MEDIUM = "Medium"
    FAIR = "Fair"


@dataclass
class CharacterLock:
    """
    Maintains consistent character appearance across multiple prompts.
    
    Components:
    - Sex (Male/Female/Androgynous)
    - Body Style (Athletic, Stocky, Slim, Curvy, etc.)
    - Hairstyle (Buzz cut, High-top fade, Long braids, Undercut, etc.)
    - Skin Tone (Porcelain, Deep bronze, Caramel, Olive, etc.)
    
    Generates a Character ID that persists across prompts.
    """
    sex: Sex
    body_style: BodyStyle
    hairstyle: Hairstyle
    skin_tone: SkinTone
    character_id: str = field(default_factory=lambda: f"CHAR_{uuid.uuid4().hex[:8].upper()}")
    
    def __post_init__(self):
        # Ensure character_id is set
        if not hasattr(self, 'character_id') or not self.character_id:
            self.character_id = f"CHAR_{uuid.uuid4().hex[:8].upper()}"
    
    def to_dict(self) -> Dict[str, str]:
        """Convert to dictionary for serialization"""
        return {
            "sex": self.sex.value,
            "body_style": self.body_style.value,
            "hairstyle": self.hairstyle.value,
            "skin_tone": self.skin_tone.value,
            "character_id": self.character_id
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, str]) -> 'CharacterLock':
        """Create from dictionary"""
        return cls(
            sex=Sex(data.get("sex", "Male")),
            body_style=BodyStyle(data.get("body_style", "Athletic")),
            hairstyle=Hairstyle(data.get("hairstyle", "Buzz cut")),
            skin_tone=SkinTone(data.get("skin_tone", "Deep bronze")),
            character_id=data.get("character_id", f"CHAR_{uuid.uuid4().hex[:8].upper()}")
        )
    
    def get_description(self) -> str:
        """Generate character description for prompts"""
        parts = [
            self.body_style.value.lower(),
            self.sex.value.lower(),
            f"with a {self.hairstyle.value.lower()}",
            f"and {self.skin_tone.value.lower()} skin tone"
        ]
        return " ".join(parts)
    
    def get_hyper_detailed_description(self) -> str:
        """Generate hyper-detailed character description"""
        return f"A hyper-detailed {self.get_description()}"


# =============================================================================
# 2. RANDOM DRIP MODE
# =============================================================================

@dataclass
class RandomDripMode:
    """
    Randomizes clothing, jewelry, and shoes while preserving Character Lock.
    
    Randomizable Elements:
    - Tops (from Streetwear database)
    - Bottoms (from Streetwear database)
    - Footwear (from Streetwear database)
    - Jewelry (from Jewelry Layering Engine)
    
    RULE: Character Lock (sex, body, hairstyle, skin) NEVER changes.
    """
    character_lock: CharacterLock
    tops: List[StreetwearItem] = field(default_factory=list)
    bottoms: List[StreetwearItem] = field(default_factory=list)
    footwear: List[StreetwearItem] = field(default_factory=list)
    jewelry: List[StreetwearItem] = field(default_factory=list)
    
    def __post_init__(self):
        # Initialize with random items if empty
        if not self.tops:
            self.tops = [get_random_streetwear("Tops") for _ in range(3)]
        if not self.bottoms:
            self.bottoms = [get_random_streetwear("Bottoms") for _ in range(3)]
        if not self.footwear:
            self.footwear = [get_random_streetwear("Footwear") for _ in range(3)]
        if not self.jewelry:
            self.jewelry = [get_random_streetwear("Jewelry") for _ in range(4)]
    
    def randomize_outfit(self) -> Tuple[StreetwearItem, StreetwearItem, StreetwearItem]:
        """Generate a random outfit (top, bottom, footwear)"""
        top = random.choice(self.tops)
        bottom = random.choice(self.bottoms)
        shoe = random.choice(self.footwear)
        return top, bottom, shoe
    
    def randomize_full_drip(self) -> Dict[str, Any]:
        """Generate complete random drip including jewelry"""
        top, bottom, shoe = self.randomize_outfit()
        jewelry_items = random.sample(self.jewelry, min(3, len(self.jewelry)))
        
        return {
            "top": top,
            "bottom": bottom,
            "footwear": shoe,
            "jewelry": jewelry_items,
            "character": self.character_lock
        }
    
    def get_drip_description(self, top: StreetwearItem, bottom: StreetwearItem, 
                            shoe: StreetwearItem) -> str:
        """Generate drip description"""
        parts = [
            f"wearing a {top.brand} {top.name}",
            f"{bottom.brand} {bottom.name}",
            f"and {shoe.brand} {shoe.name}"
        ]
        return ", ".join(parts)


# =============================================================================
# 3. COLOR POP LOGIC™
# =============================================================================

@dataclass
class ColorPopLogic:
    """
    Auto-suggests contrasting colors between clothes and vehicle for maximum visual impact.
    
    Rules:
    - If clothes are dark, vehicle gets bright/metallic colors (Solar Gold, Chrome Mirror, etc.)
    - If clothes are light, vehicle gets deep/dark colors (Matte Black, Plum Crazy, etc.)
    - If clothes are colorful, vehicle gets monochrome or complementary colors
    """
    
    @staticmethod
    def get_contrasting_paint(clothing_color: str) -> Paint:
        """Get a contrasting paint color based on clothing color"""
        from .assets import ALL_PAINTS, HOK_COLORS, FINISHES
        
        color_class = classify_color(clothing_color)
        
        if color_class == "dark":
            # Bright/metallic colors
            bright_paints = [p for p in ALL_PAINTS 
                           if any(word in str(p).lower() for word in 
                                 ["gold", "silver", "chrome", "solar", "mirror", "holographic"])]
            if bright_paints:
                return random.choice(bright_paints)
        
        elif color_class == "light":
            # Deep/dark colors
            deep_paints = [p for p in ALL_PAINTS 
                          if any(word in str(p).lower() for word in 
                                ["black", "plum", "dark", "deep", "matte"])]
            if deep_paints:
                return random.choice(deep_paints)
        
        # Default: House of Kolor Solar Gold (most versatile)
        return random.choice(HOK_COLORS)
    
    @staticmethod
    def get_vehicle_paint_for_outfit(top: StreetwearItem, bottom: StreetwearItem) -> Paint:
        """Get vehicle paint that contrasts with outfit"""
        # Combine top and bottom colors
        outfit_colors = f"{top.name} {bottom.name}"
        return ColorPopLogic.get_contrasting_paint(outfit_colors)


# =============================================================================
# 4. DWD EMBLEM SYSTEM
# =============================================================================

class EmblemType(Enum):
    WATERMARK = "Watermark"
    VEHICLE_DECAL = "Vehicle Decal"
    GRAFFITI = "Graffiti"
    CARVED = "Carved"
    SIGIL = "Sigil"
    FIRE_SIGIL = "Fire Sigil"
    CROWN = "Crown"


class EmblemPlacement(Enum):
    UPPER_RIGHT = "Upper right"
    LOWER_LEFT = "Lower left"
    CENTER = "Center"
    ON_VEHICLE = "On vehicle"
    ON_CLOTHING = "On clothing"
    FLOATING = "Floating"
    ON_HOOD = "On hood"
    ON_DOOR = "On door"
    ON_TRUNK = "On trunk"
    ON_WALL = "On wall"
    ON_GROUND = "On ground"


@dataclass
class DWDEmblemSystem:
    """
    Places the DWD emblem (D with dollar-sign lines) in the scene.
    
    Emblem Types:
    1. Watermark (subtle, corner placement)
    2. Vehicle Decal (on hood, door, trunk)
    3. Graffiti (wall, ground, background)
    4. Carved (into wood, metal, stone)
    5. Sigil (floating, glowing)
    6. Fire Sigil (flaming DWD)
    7. Crown (DWD crown emblem)
    
    Placement Options: Upper right, Lower left, Center, On vehicle, On clothing, Floating, etc.
    """
    emblem_type: EmblemType = EmblemType.WATERMARK
    placement: EmblemPlacement = EmblemPlacement.UPPER_RIGHT
    color: str = "gold"
    size: str = "subtle"
    
    def get_emblem_description(self) -> str:
        """Generate emblem description for prompts"""
        descriptions = {
            (EmblemType.WATERMARK, EmblemPlacement.UPPER_RIGHT): 
                f"DWD emblem (gold 'D' with dollar-sign lines) subtly watermarked in the upper right corner",
            (EmblemType.WATERMARK, EmblemPlacement.LOWER_LEFT): 
                f"DWD emblem (gold 'D' with dollar-sign lines) subtly watermarked in the lower left corner",
            
            (EmblemType.VEHICLE_DECAL, EmblemPlacement.ON_HOOD): 
                f"DWD emblem (gold 'D' with dollar-sign lines) as a decal on the vehicle's hood",
            (EmblemType.VEHICLE_DECAL, EmblemPlacement.ON_DOOR): 
                f"DWD emblem (gold 'D' with dollar-sign lines) as a decal on the vehicle's door",
            (EmblemType.VEHICLE_DECAL, EmblemPlacement.ON_TRUNK): 
                f"DWD emblem (gold 'D' with dollar-sign lines) as a decal on the vehicle's trunk",
            
            (EmblemType.GRAFFITI, EmblemPlacement.ON_WALL): 
                f"DWD fire sigil graffitied on the wall in electric blue and gold",
            (EmblemType.GRAFFITI, EmblemPlacement.ON_GROUND): 
                f"DWD graffiti (gold 'D' with dollar-sign lines) spray-painted on the ground",
            
            (EmblemType.CARVED, EmblemPlacement.ON_VEHICLE): 
                f"DWD crown emblem carved into the truck's wood bed liner",
            
            (EmblemType.SIGIL, EmblemPlacement.FLOATING): 
                f"DWD sigil (stylized 'D' with dollar-sign lines) floating in the air emitting a soft gold aura",
            
            (EmblemType.FIRE_SIGIL, EmblemPlacement.FLOATING): 
                f"DWD fire sigil (flaming 'D' with dollar-sign lines) floating above the scene",
            
            (EmblemType.CROWN, EmblemPlacement.CENTER): 
                f"DWD crown emblem prominently displayed in the center",
        }
        
        key = (self.emblem_type, self.placement)
        if key in descriptions:
            return descriptions[key]
        
        # Generic fallback
        return f"DWD emblem (gold 'D' with dollar-sign lines) {self.placement.value.lower()} in the scene"
    
    @classmethod
    def create_random(cls) -> 'DWDEmblemSystem':
        """Create a random emblem configuration"""
        emblem_type = random.choice(list(EmblemType))
        
        # Map emblem types to appropriate placements
        if emblem_type == EmblemType.WATERMARK:
            placement = random.choice([EmblemPlacement.UPPER_RIGHT, EmblemPlacement.LOWER_LEFT])
        elif emblem_type == EmblemType.VEHICLE_DECAL:
            placement = random.choice([EmblemPlacement.ON_HOOD, EmblemPlacement.ON_DOOR, 
                                       EmblemPlacement.ON_TRUNK, EmblemPlacement.ON_VEHICLE])
        elif emblem_type == EmblemType.GRAFFITI:
            placement = random.choice([EmblemPlacement.ON_WALL, EmblemPlacement.ON_GROUND])
        elif emblem_type == EmblemType.CARVED:
            placement = EmblemPlacement.ON_VEHICLE
        elif emblem_type == EmblemType.SIGIL:
            placement = EmblemPlacement.FLOATING
        elif emblem_type == EmblemType.FIRE_SIGIL:
            placement = EmblemPlacement.FLOATING
        else:  # CROWN
            placement = random.choice([EmblemPlacement.CENTER, EmblemPlacement.ON_VEHICLE])
        
        colors = ["gold", "electric blue", "neon pink", "silver", "chrome"]
        color = random.choice(colors)
        
        return cls(emblem_type=emblem_type, placement=placement, color=color)


# =============================================================================
# 5. JEWELRY LAYERING ENGINE
# =============================================================================

class MetalType(Enum):
    GOLD = "gold"
    SILVER = "silver"
    PLATINUM = "platinum"
    ROSE_GOLD = "rose gold"
    YELLOW_GOLD = "yellow gold"
    WHITE_GOLD = "white gold"
    STEEL = "steel"
    STAINLESS_STEEL = "stainless steel"


class JewelryCategory(Enum):
    CHAIN = "Chain"
    PENDANT = "Pendant"
    RING = "Ring"
    BRACELET = "Bracelet"
    GRILLZ = "Grillz"
    WATCH = "Watch"


@dataclass
class JewelryItem:
    """Represents a jewelry item with details"""
    name: str
    category: JewelryCategory
    metal: MetalType
    size: Optional[str] = None
    description: Optional[str] = None
    brand: Optional[str] = None
    
    def __str__(self) -> str:
        parts = [self.name]
        if self.brand:
            parts.insert(0, self.brand)
        if self.size:
            parts.append(self.size)
        if self.metal:
            parts.append(f"in {self.metal.value}")
        return " ".join(parts)


# Jewelry Database
CHAINS = [
    JewelryItem("Cuban link chain", JewelryCategory.CHAIN, MetalType.YELLOW_GOLD, "30-inch", "14k"),
    JewelryItem("Cuban link chain", JewelryCategory.CHAIN, MetalType.SILVER, "30-inch", "sterling"),
    JewelryItem("Cuban link chain", JewelryCategory.CHAIN, MetalType.PLATINUM, "24-inch", "solid"),
    JewelryItem("Chino link chain", JewelryCategory.CHAIN, MetalType.YELLOW_GOLD, "24-inch", "14k"),
    JewelryItem("Franco link chain", JewelryCategory.CHAIN, MetalType.WHITE_GOLD, "22-inch", "14k"),
    JewelryItem("Rope chain", JewelryCategory.CHAIN, MetalType.YELLOW_GOLD, "28-inch", "14k"),
    JewelryItem("Figaro chain", JewelryCategory.CHAIN, MetalType.SILVER, "24-inch", "sterling"),
    JewelryItem("Box chain", JewelryCategory.CHAIN, MetalType.PLATINUM, "20-inch", "solid"),
]

PENDANTS = [
    JewelryItem("Jesus piece pendant", JewelryCategory.PENDANT, MetalType.YELLOW_GOLD, description="diamond-encrusted"),
    JewelryItem("Cross pendant", JewelryCategory.PENDANT, MetalType.SILVER, description="diamond-encrusted"),
    JewelryItem("Medusa pendant", JewelryCategory.PENDANT, MetalType.YELLOW_GOLD, description="diamond-encrusted"),
    JewelryItem("DWD logo pendant", JewelryCategory.PENDANT, MetalType.GOLD, description="custom"),
    JewelryItem("Lion head pendant", JewelryCategory.PENDANT, MetalType.ROSE_GOLD, description="detailed"),
]

RINGS = [
    JewelryItem("Serpenti ring", JewelryCategory.RING, MetalType.YELLOW_GOLD, brand="Bulgari", description="with pavé diamonds"),
    JewelryItem("Trinity ring", JewelryCategory.RING, MetalType.ROSE_GOLD, brand="Cartier"),
    JewelryItem("Signet ring", JewelryCategory.RING, MetalType.PLATINUM, description="engraved"),
    JewelryItem("Diamond band", JewelryCategory.RING, MetalType.WHITE_GOLD, description="pavé set"),
]

BRACELETS = [
    JewelryItem("Love bracelet", JewelryCategory.BRACELET, MetalType.YELLOW_GOLD, brand="Cartier"),
    JewelryItem("Love bracelet", JewelryCategory.BRACELET, MetalType.SILVER, brand="Cartier"),
    JewelryItem("GG bracelet", JewelryCategory.BRACELET, MetalType.YELLOW_GOLD, brand="Gucci"),
    JewelryItem("Chain bracelet", JewelryCategory.BRACELET, MetalType.SILVER, description="Cuban link style"),
]

GRILLZ = [
    JewelryItem("Custom grill", JewelryCategory.GRILLZ, MetalType.GOLD, description="10k gold with diamond inlays"),
    JewelryItem("Diamond grill", JewelryCategory.GRILLZ, MetalType.PLATINUM, description="full diamond encrusted"),
    JewelryItem("Gold grill", JewelryCategory.GRILLZ, MetalType.YELLOW_GOLD, description="14k gold"),
]

WATCHES = [
    JewelryItem("Day-Date President", JewelryCategory.WATCH, MetalType.YELLOW_GOLD, "40mm", "Rolex", "iced-out with diamond bezel"),
    JewelryItem("Day-Date President", JewelryCategory.WATCH, MetalType.ROSE_GOLD, "40mm", "Rolex", "iced-out"),
    JewelryItem("Five Time Zone", JewelryCategory.WATCH, MetalType.ROSE_GOLD, "18k", "Jacob & Co."),
    JewelryItem("Submariner", JewelryCategory.WATCH, MetalType.STEEL, "40mm", "Rolex"),
    JewelryItem("Datejust", JewelryCategory.WATCH, MetalType.YELLOW_GOLD, "36mm", "Rolex"),
    JewelryItem("Royal Oak", JewelryCategory.WATCH, MetalType.STEEL, "41mm", "Audemars Piguet"),
]

JEWELRY_DATABASE = {
    JewelryCategory.CHAIN: CHAINS,
    JewelryCategory.PENDANT: PENDANTS,
    JewelryCategory.RING: RINGS,
    JewelryCategory.BRACELET: BRACELETS,
    JewelryCategory.GRILLZ: GRILLZ,
    JewelryCategory.WATCH: WATCHES,
}


@dataclass
class JewelryLayeringEngine:
    """
    Smartly pairs and layers jewelry for realistic, non-clipping results.
    
    Jewelry Categories:
    1. Chains (Cuban, Chino, Franco, Rope, etc.)
    2. Pendants (Jesus piece, Cross, Medusa, etc.)
    3. Rings (Bulgari Serpenti, Cartier, etc.)
    4. Bracelets (Cartier Love, Gucci, etc.)
    5. Grillz (10k gold, diamond inlays, etc.)
    6. Watches (Rolex, Jacob & Co., etc.)
    
    Layering Rules:
    - Max 3 chains at once (Cuban + Franco + Rope)
    - Pendants must match chain metal (gold/silver/platinum)
    - Watches must complement other jewelry (no clashing metals)
    - Grillz only with streetwear/casual fits
    """
    metal_preference: MetalType = MetalType.YELLOW_GOLD
    max_chains: int = 3
    include_pendant: bool = True
    include_watch: bool = True
    include_bracelet: bool = True
    include_ring: bool = True
    include_grillz: bool = False
    
    def generate_layered_jewelry(self) -> List[JewelryItem]:
        """Generate a properly layered jewelry set"""
        jewelry = []
        
        # 1. Chains (up to max_chains)
        available_chains = [c for c in CHAINS if c.metal == self.metal_preference]
        num_chains = min(random.randint(1, self.max_chains), len(available_chains))
        selected_chains = random.sample(available_chains, num_chains)
        jewelry.extend(selected_chains)
        
        # 2. Pendant (must match chain metal)
        if self.include_pendant and selected_chains:
            chain_metal = selected_chains[0].metal
            available_pendants = [p for p in PENDANTS if p.metal == chain_metal]
            if available_pendants:
                pendant = random.choice(available_pendants)
                jewelry.append(pendant)
        
        # 3. Watch (must complement chains)
        if self.include_watch:
            available_watches = [w for w in WATCHES 
                               if w.metal == self.metal_preference or 
                               w.metal.value in ["steel", "stainless"]]
            if available_watches:
                watch = random.choice(available_watches)
                jewelry.append(watch)
        
        # 4. Bracelet
        if self.include_bracelet:
            available_bracelets = [b for b in BRACELETS if b.metal == self.metal_preference]
            if available_bracelets:
                bracelet = random.choice(available_bracelets)
                jewelry.append(bracelet)
        
        # 5. Ring
        if self.include_ring:
            available_rings = [r for r in RINGS if r.metal == self.metal_preference]
            if available_rings:
                ring = random.choice(available_rings)
                jewelry.append(ring)
        
        # 6. Grillz (only for streetwear)
        if self.include_grillz:
            grill = random.choice(GRILLZ)
            jewelry.append(grill)
        
        return jewelry
    
    def get_jewelry_description(self, jewelry: List[JewelryItem]) -> str:
        """Generate jewelry description for prompts"""
        if not jewelry:
            return ""
        
        parts = []
        chains = [j for j in jewelry if j.category == JewelryCategory.CHAIN]
        pendants = [j for j in jewelry if j.category == JewelryCategory.PENDANT]
        watches = [j for j in jewelry if j.category == JewelryCategory.WATCH]
        bracelets = [j for j in jewelry if j.category == JewelryCategory.BRACELET]
        rings = [j for j in jewelry if j.category == JewelryCategory.RING]
        grillz = [j for j in jewelry if j.category == JewelryCategory.GRILLZ]
        
        # Format chains
        if chains:
            chain_strs = [str(c) for c in chains]
            if len(chain_strs) > 1:
                parts.append(f"a {' and '.join(chain_strs)}")
            else:
                parts.append(f"a {chain_strs[0]}")
        
        # Add pendants to chains
        if chains and pendants:
            pendant = pendants[0]
            if len(chains) > 1:
                parts[-1] = f"{parts[-1]} with a {pendant.description or str(pendant)} pendant"
            else:
                parts[-1] = f"{parts[-1]} with a {pendant.description or str(pendant)} pendant"
        
        # Add other jewelry
        if watches:
            watch = watches[0]
            parts.append(f"a {watch}")
        
        if bracelets:
            bracelet = bracelets[0]
            parts.append(f"a {bracelet}")
        
        if rings:
            ring = rings[0]
            parts.append(f"a {ring}")
        
        if grillz:
            grill = grillz[0]
            parts.append(f"{grill.description or str(grill)}")
        
        if len(parts) == 1:
            return f"Dripping in {parts[0]}"
        else:
            return f"Dripping in {', '.join(parts[:-1])}, and {parts[-1]}"


# =============================================================================
# 6. ANIMAL ASSETS LOGIC
# =============================================================================

@dataclass
class AnimalAssetsLogic:
    """
    Places animals in scenes with realistic poses and interactions.
    
    Animals & Poses:
    - Grizzly Bear: Throne, Street, Warehouse
    - Cane Corso: Street, Warehouse, Lounge
    - White Tiger: Throne, Street, Warehouse, Lounge, Runway
    - Albino Python: Street (around neck), Warehouse, Lounge
    - Raven: Street, Warehouse, Lounge
    - White Wolf: Throne, Street, Warehouse, Lounge, Runway
    - Kentucky Wildcats: Lounge
    """
    
    @staticmethod
    def get_valid_poses(animal_name: str) -> List[str]:
        """Get valid poses for an animal"""
        animal = next((a for a in ANIMALS_LIST if a.name.lower() == animal_name.lower()), None)
        if animal:
            return animal.valid_poses
        return ["Street"]  # Default
    
    @staticmethod
    def get_animal_action(animal: Animal, pose: str, location: str = "") -> str:
        """Generate animal action description based on pose and location"""
        animal_name = animal.name.lower()
        
        actions = {
            "grizzly bear": {
                "Throne": f"A majestic {animal.name} sits enthroned on a rusted car hood to his left",
                "Street": f"A massive {animal.name} stands guard behind him",
                "Warehouse": f"A powerful {animal.name} prowls in the shadows of the warehouse",
            },
            "cane corso": {
                "Street": f"A muscular {animal.name} sits obediently at his side, tongue lolling in the warm sun",
                "Warehouse": f"A loyal {animal.name} stands alert beside the vehicle",
                "Lounge": f"A relaxed {animal.name} lounges at his feet",
            },
            "white tiger": {
                "Throne": f"A majestic {animal.name} sits enthroned beside him",
                "Street": f"A stunning {animal.name} walks gracefully beside him",
                "Warehouse": f"A sleek {animal.name} lounges elegantly across the vehicle's hood",
                "Lounge": f"A beautiful {animal.name} rests peacefully nearby",
                "Runway": f"A magnificent {animal.name} strides confidently down the runway",
            },
            "albino python": {
                "Street": f"An {animal.name} draped elegantly around his neck",
                "Warehouse": f"An {animal.name} coiled on a nearby crate",
                "Lounge": f"An {animal.name} resting on his shoulder",
            },
            "raven": {
                "Street": f"A {animal.name} with iridescent feathers perches on his shoulder",
                "Warehouse": f"A {animal.name} watches from a high beam in the warehouse",
                "Lounge": f"A {animal.name} perches on the armrest beside him",
            },
            "white wolf": {
                "Throne": f"A majestic {animal.name} sits enthroned beside him",
                "Street": f"A noble {animal.name} walks at his side",
                "Warehouse": f"A proud {animal.name} stands guard in the warehouse",
                "Lounge": f"A beautiful {animal.name} rests peacefully nearby",
                "Runway": f"A magnificent {animal.name} strides confidently down the runway",
            },
            "kentucky wildcats": {
                "Lounge": "Kentucky wildcats lounge playfully in the background",
            }
        }
        
        if animal_name in actions and pose in actions[animal_name]:
            return actions[animal_name][pose]
        
        # Generic fallback
        return f"A {animal.name} {pose.lower()} in the scene"


# =============================================================================
# 7. LOCK LOGIC
# =============================================================================

class LockableElement(Enum):
    FACE = "Face"
    POSE = "Pose"
    CHAIN = "Chain"
    VEHICLE = "Vehicle"
    GENDER = "Gender"
    PET_PROP = "Pet/Prop"


@dataclass
class LockLogic:
    """
    Freezes specific elements across multiple prompts.
    
    Lockable Elements:
    - Face (expression, features)
    - Pose (standing, leaning, sitting, etc.)
    - Chain (jewelry remains identical)
    - Vehicle (same car, same angle)
    - Gender (Character Lock)
    - Pet/Prop (animal or object stays)
    
    Example: [LOCK: Face, Pose, Chain] - Same expression, same lean, same gold chain
    """
    locked_elements: List[LockableElement] = field(default_factory=list)
    
    def __post_init__(self):
        # Convert string inputs to enum if needed
        if self.locked_elements and isinstance(self.locked_elements[0], str):
            self.locked_elements = [LockableElement(e) for e in self.locked_elements]
    
    def add_lock(self, element: LockableElement) -> None:
        """Add an element to lock"""
        if element not in self.locked_elements:
            self.locked_elements.append(element)
    
    def remove_lock(self, element: LockableElement) -> None:
        """Remove an element from lock"""
        if element in self.locked_elements:
            self.locked_elements.remove(element)
    
    def is_locked(self, element: LockableElement) -> bool:
        """Check if an element is locked"""
        return element in self.locked_elements
    
    def get_lock_description(self) -> str:
        """Generate lock description for prompts"""
        if not self.locked_elements:
            return ""
        
        lock_names = [e.value for e in self.locked_elements]
        return f"[LOCK: {', '.join(lock_names)}]"


# =============================================================================
# 8. STEP-BACK LOGIC™
# =============================================================================

class ShotType(Enum):
    TIGHT = "Tight"
    MEDIUM = "Medium"
    WIDE = "Wide"
    ENVIRONMENTAL = "Environmental"


@dataclass
class StepBackLogic:
    """
    Ensures full-body, full-vehicle, full-environment shots with proper framing.
    
    Distance Guidelines:
    - Tight: 0-5ft - Detail shots (jewelry, face, etc.)
    - Medium: 5-15ft - Half-body, partial vehicle
    - Wide: 15-25ft - Full subject + vehicle
    - Environmental: 25-50ft - Full scene (subject + vehicle + background)
    
    Framing Rules:
    - No cropping of subject, vehicle, or key assets
    - No clutter in background
    - Perfect composition (rule of thirds, leading lines)
    """
    shot_type: ShotType = ShotType.WIDE
    distance_ft: int = 25
    framing_description: str = ""
    
    def __post_init__(self):
        # Set default distance based on shot type
        if self.shot_type == ShotType.TIGHT:
            self.distance_ft = random.randint(0, 5)
            self.framing_description = "Tight detail shot"
        elif self.shot_type == ShotType.MEDIUM:
            self.distance_ft = random.randint(5, 15)
            self.framing_description = "Medium half-body shot"
        elif self.shot_type == ShotType.WIDE:
            self.distance_ft = random.randint(15, 25)
            self.framing_description = "Wide full-body shot"
        else:  # ENVIRONMENTAL
            self.distance_ft = random.randint(25, 50)
            self.framing_description = "Environmental full-scene shot"
    
    def get_step_back_description(self, mode: str = "cinematic") -> str:
        """Generate STEP-BACK description for prompts"""
        # Mode-specific defaults
        mode_defaults = {
            "cinematic": (ShotType.WIDE, 25, "Wide environmental shot"),
            "vogue": (ShotType.MEDIUM, 15, "Full-body fashion shot"),
            "candid": (ShotType.WIDE, 20, "Wide environmental shot"),
            "abstract": (ShotType.TIGHT, 5, "Tight surreal shot"),
            "gritty": (ShotType.MEDIUM, 15, "Medium gritty shot"),
        }
        
        if mode in mode_defaults:
            shot_type, distance, framing = mode_defaults[mode]
            self.shot_type = shot_type
            self.distance_ft = distance
            self.framing_description = framing
        
        # Generate camera position description
        if self.shot_type == ShotType.TIGHT:
            camera_pos = f"camera positioned {self.distance_ft}-{self.distance_ft+5} feet back"
        elif self.shot_type == ShotType.MEDIUM:
            camera_pos = f"camera positioned {self.distance_ft}-{self.distance_ft+10} feet back"
        elif self.shot_type == ShotType.WIDE:
            camera_pos = f"camera positioned {self.distance_ft}-{self.distance_ft+10} feet back"
        else:  # ENVIRONMENTAL
            camera_pos = f"camera positioned {self.distance_ft}-{self.distance_ft+25} feet back"
        
        return f"STEP-BACK™ {self.distance_ft}ft  FRAMING: {self.framing_description}, {camera_pos} to capture full subject, vehicle, and background"
    
    @classmethod
    def for_mode(cls, mode: str) -> 'StepBackLogic':
        """Create StepBackLogic optimized for a specific mode"""
        mode_configs = {
            "cinematic": cls(ShotType.WIDE, 25, "Wide environmental shot"),
            "vogue": cls(ShotType.MEDIUM, 15, "Full-body fashion shot"),
            "candid": cls(ShotType.WIDE, 20, "Wide environmental shot"),
            "abstract": cls(ShotType.TIGHT, 5, "Tight surreal shot"),
            "gritty": cls(ShotType.MEDIUM, 15, "Medium gritty shot"),
        }
        return mode_configs.get(mode, cls())


# =============================================================================
# 9. CLEAN CANVAS LOGIC™
# =============================================================================

@dataclass
class CleanCanvasLogic:
    """
    Ensures no visual clutter, no distractions, no unrealistic elements.
    
    Rules:
    - Allowed: DWD branding, realistic textures, authentic lighting
    - Banned: Watermarks (except DWD), logos, fake text, extra limbs, 
              warped hands, melted faces, plastic skin, blurry focus, 
              low resolution, oversmoothing, cartoon style (unless intended)
    """
    
    @staticmethod
    def get_negative_prompt() -> str:
        """Generate standard negative prompt"""
        negatives = [
            "no extra fingers",
            "no distortions",
            "no unnatural features",
            "no plastic skin",
            "no blurry focus",
            "no low resolution",
            "no oversharpening",
            "no artificial smoothing",
            "no watermark",
            "no logo",
            "no warped hands",
            "no melted face",
            "no fake text",
            "no duplicate limbs",
            "no cartoon style unless intended",
            "no blurry eyes",
            "no deformed anatomy"
        ]
        return f"Exclude: {', '.join(negatives)}"
    
    @staticmethod
    def get_quality_assurance_prompt() -> str:
        """Generate quality assurance additions"""
        qa_items = [
            "true-to-brand materials",
            "authentic textures",
            "realistic proportions",
            "natural lighting",
            "sharp focus",
            "high detail"
        ]
        return ", ".join(qa_items)
    
    @staticmethod
    def validate_prompt(prompt: str) -> List[str]:
        """Validate a prompt for clean canvas compliance"""
        issues = []
        
        # Check for banned terms
        banned_terms = [
            "watermark", "logo", "extra fingers", "warped hands", 
            "melted face", "plastic skin", "blurry", "low resolution"
        ]
        
        for term in banned_terms:
            if term in prompt.lower() and "exclude:" not in prompt.lower()[:prompt.lower().index(term)]:
                issues.append(f"Found banned term: {term}")
        
        return issues
