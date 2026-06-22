"""
Main Prompt Generator for DA DRIP Visualizer v4.2

Constructs text-only mega-prompts for AI image generation.
"""

import random
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field

from .assets import (
    Vehicle, Paint, Wheel, StreetwearItem, Animal, 
    get_random_vehicle, get_random_paint, get_random_wheels,
    get_random_streetwear, get_random_animal, get_random_location
)
from .logic import (
    CharacterLock, Sex, BodyStyle, Hairstyle, SkinTone,
    RandomDripMode, ColorPopLogic, DWDEmblemSystem,
    JewelryLayeringEngine, MetalType, AnimalAssetsLogic,
    LockLogic, LockableElement, StepBackLogic, CleanCanvasLogic
)
from .modes import ModeSystem, ModeType


@dataclass
class DWDPromptGenerator:
    """
    Main prompt generator class that combines all systems to create mega-prompts.
    
    Standard Format:
    [ANCHOR]
    [Subject Description] [Drip] [Jewelry] [Pose] [Vehicle + Mods] [Animal] 
    [Location] [Lighting/Camera] [STEP-BACK™ + FRAMING] [Style/Quality] [Aspect Ratio]
    """
    mode_system: ModeSystem = field(default_factory=ModeSystem)
    character_lock: Optional[CharacterLock] = None
    vehicle: Optional[Vehicle] = None
    paint: Optional[Paint] = None
    wheels: Optional[Wheel] = None
    location: Optional[str] = None
    animal: Optional[Animal] = None
    animal_pose: str = "Street"
    jewelry_engine: JewelryLayeringEngine = field(default_factory=JewelryLayeringEngine)
    emblem_system: DWDEmblemSystem = field(default_factory=DWDEmblemSystem)
    step_back_logic: StepBackLogic = field(default_factory=StepBackLogic)
    lock_logic: LockLogic = field(default_factory=LockLogic)
    use_color_pop: bool = True
    use_random_drip: bool = False
    
    def __post_init__(self):
        # Initialize with defaults if not provided
        if self.character_lock is None:
            self.character_lock = CharacterLock(
                sex=Sex.MALE,
                body_style=BodyStyle.MUSCULAR,
                hairstyle=Hairstyle.HIGH_TOP_FADE,
                skin_tone=SkinTone.DEEP_BRONZE
            )
        
        if self.vehicle is None:
            self.vehicle = get_random_vehicle()
        
        if self.paint is None:
            self.paint = get_random_paint()
        
        if self.wheels is None:
            self.wheels = get_random_wheels()
        
        if self.location is None:
            self.location = get_random_location()
        
        if self.animal is None:
            self.animal = get_random_animal()
        
        # Ensure animal pose is valid
        valid_poses = AnimalAssetsLogic.get_valid_poses(self.animal.name)
        if self.animal_pose not in valid_poses:
            self.animal_pose = valid_poses[0] if valid_poses else "Street"
    
    def set_mode(self, mode: str) -> None:
        """Set the generation mode"""
        self.mode_system = ModeSystem.from_string(mode)
        self.step_back_logic = StepBackLogic.for_mode(mode)
    
    def set_character(self, sex: str, body_style: str, hairstyle: str, skin_tone: str) -> None:
        """Set character lock parameters"""
        sex_enum = Sex[sex.upper()] if hasattr(Sex, sex.upper()) else Sex.MALE
        body_enum = BodyStyle[body_style.upper()] if hasattr(BodyStyle, body_style.upper()) else BodyStyle.MUSCULAR
        hair_enum = Hairstyle[hairstyle.upper().replace(" ", "_")] if hasattr(Hairstyle, hairstyle.upper().replace(" ", "_")) else Hairstyle.HIGH_TOP_FADE
        skin_enum = SkinTone[skin_tone.upper()] if hasattr(SkinTone, skin_tone.upper()) else SkinTone.DEEP_BRONZE
        
        self.character_lock = CharacterLock(
            sex=sex_enum,
            body_style=body_enum,
            hairstyle=hair_enum,
            skin_tone=skin_enum
        )
    
    def randomize_all(self) -> None:
        """Randomize all components"""
        self.vehicle = get_random_vehicle()
        self.paint = get_random_paint()
        self.wheels = get_random_wheels()
        self.location = get_random_location()
        self.animal = get_random_animal()
        
        valid_poses = AnimalAssetsLogic.get_valid_poses(self.animal.name)
        self.animal_pose = random.choice(valid_poses) if valid_poses else "Street"
        
        # Randomize jewelry engine settings
        self.jewelry_engine.metal_preference = random.choice(list(MetalType))
        self.jewelry_engine.max_chains = random.randint(1, 3)
        
        # Randomize emblem
        self.emblem_system = DWDEmblemSystem.create_random()
    
    def generate_vehicle_description(self) -> str:
        """Generate vehicle description with paint and wheels"""
        parts = [str(self.vehicle)]
        
        # Add paint
        if self.paint:
            parts.append(f"with {self.paint}")
        
        # Add wheels
        if self.wheels:
            parts.append(f"and {self.wheels}")
        
        return " ".join(parts)
    
    def generate_animal_description(self) -> str:
        """Generate animal description with pose"""
        if not self.animal:
            return ""
        
        return AnimalAssetsLogic.get_animal_action(
            self.animal, self.animal_pose, self.location or ""
        )
    
    def generate_jewelry_description(self) -> str:
        """Generate jewelry description using the layering engine"""
        jewelry = self.jewelry_engine.generate_layered_jewelry()
        return self.jewelry_engine.get_jewelry_description(jewelry)
    
    def generate_drip_description(self) -> str:
        """Generate drip (clothing) description"""
        if self.use_random_drip:
            # Use random drip mode
            drip_mode = RandomDripMode(self.character_lock)
            top, bottom, shoe = drip_mode.randomize_outfit()
            return drip_mode.get_drip_description(top, bottom, shoe)
        else:
            # Use predefined or random streetwear
            top = get_random_streetwear("Tops")
            bottom = get_random_streetwear("Bottoms")
            shoe = get_random_streetwear("Footwear")
            return f"wearing a {top.brand} {top.name}, {bottom.brand} {bottom.name}, and {shoe.brand} {shoe.name}"
    
    def generate_character_description(self) -> str:
        """Generate character description"""
        return self.character_lock.get_hyper_detailed_description()
    
    def generate_location_description(self) -> str:
        """Generate location description"""
        if not self.location:
            return ""
        
        # Add DWD emblem to location if appropriate
        emblem_desc = self.emblem_system.get_emblem_description()
        
        if "warehouse" in self.location.lower():
            return f"{self.location} with neon DWD graffiti. {emblem_desc}"
        elif "penthouse" in self.location.lower():
            return f"{self.location} background with marble floors, floor-to-ceiling windows showing a city skyline at dusk, and {emblem_desc}"
        elif "backroad" in self.location.lower():
            return f"{self.location} setting with crunchy autumn leaves, rusted barbed wire fences, and {emblem_desc}"
        else:
            return f"{self.location}. {emblem_desc}"
    
    def apply_color_pop_logic(self) -> None:
        """Apply Color Pop Logic to automatically contrast clothes and vehicle"""
        if not self.use_color_pop:
            return
        
        # Get current outfit colors
        if self.use_random_drip:
            drip_mode = RandomDripMode(self.character_lock)
            top, bottom, _ = drip_mode.randomize_outfit()
            outfit_colors = f"{top.name} {bottom.name}"
        else:
            top = get_random_streetwear("Tops")
            bottom = get_random_streetwear("Bottoms")
            outfit_colors = f"{top.name} {bottom.name}"
        
        # Get contrasting paint
        self.paint = ColorPopLogic.get_contrasting_paint(outfit_colors)
    
    def generate_prompt(self, image_id: Optional[str] = None) -> str:
        """
        Generate a complete DWD mega-prompt.
        
        This is the main method that combines all systems to create the final prompt.
        """
        # Apply color pop logic if enabled
        if self.use_color_pop:
            self.apply_color_pop_logic()
        
        # Get mode-specific components
        anchor = self.mode_system.get_anchor(image_id)
        shot_desc = self.mode_system.get_shot_description()
        quality_specs = self.mode_system.get_quality_specs()
        aspect_ratio = self.mode_system.get_aspect_ratio()
        
        # Generate component descriptions
        character_desc = self.generate_character_description()
        drip_desc = self.generate_drip_description()
        jewelry_desc = self.generate_jewelry_description()
        vehicle_desc = self.generate_vehicle_description()
        animal_desc = self.generate_animal_description()
        location_desc = self.generate_location_description()
        
        # Step-Back description
        step_back_desc = self.step_back_logic.get_step_back_description(
            self.mode_system.current_mode.value
        )
        
        # Lock description
        lock_desc = self.lock_logic.get_lock_description()
        
        # Negative prompt
        negative_prompt = CleanCanvasLogic.get_negative_prompt()
        
        # Build the prompt
        lines = []
        
        # Anchor (always first)
        lines.append(anchor)
        
        # Character + Drip + Jewelry
        character_line = f"{character_desc}, {drip_desc}."
        if jewelry_desc:
            character_line = f"{character_desc}, {drip_desc}. {jewelry_desc}."
        lines.append(character_line)
        
        # Pose + Vehicle
        pose = "Standing confidently"  # Default pose
        if self.mode_system.current_mode == ModeType.VOGUE:
            pose = "Posing elegantly"
        elif self.mode_system.current_mode == ModeType.CANDID:
            pose = "Leaning casually"
        elif self.mode_system.current_mode == ModeType.ABSTRACT:
            pose = "Seated in"
        
        vehicle_line = f"{pose} beside a {vehicle_desc}."
        lines.append(vehicle_line)
        
        # Animal
        if animal_desc:
            lines.append(animal_desc + ".")
        
        # Location
        if location_desc:
            lines.append(location_desc + ".")
        
        # Shot description
        lines.append(shot_desc + ".")
        
        # Step-Back
        lines.append(step_back_desc + ".")
        
        # Lock description
        if lock_desc:
            lines.append(lock_desc)
        
        # Quality specs + Style
        lines.append(f"{quality_specs}.")
        
        # Negative prompt
        lines.append(negative_prompt + ".")
        
        # Aspect ratio
        lines.append(aspect_ratio)
        
        # Join all lines and clean up
        prompt = " ".join(lines)
        
        # Clean up multiple spaces and periods
        prompt = prompt.replace("  ", " ").replace(". .", ". ").strip()
        
        # Ensure it ends with the aspect ratio
        if not prompt.endswith(aspect_ratio):
            prompt = prompt.rstrip(". ") + " " + aspect_ratio
        
        return prompt
    
    def generate_cinematic_prompt(self, image_id: Optional[str] = None) -> str:
        """Generate a cinematic mode prompt"""
        self.set_mode("cinematic")
        return self.generate_prompt(image_id)
    
    def generate_vogue_prompt(self, image_id: Optional[str] = None) -> str:
        """Generate a vogue mode prompt"""
        self.set_mode("vogue")
        return self.generate_prompt(image_id)
    
    def generate_candid_prompt(self, image_id: Optional[str] = None) -> str:
        """Generate a candid mode prompt"""
        self.set_mode("candid")
        return self.generate_prompt(image_id)
    
    def generate_abstract_prompt(self, image_id: Optional[str] = None) -> str:
        """Generate an abstract mode prompt"""
        self.set_mode("abstract")
        return self.generate_prompt(image_id)
    
    def generate_gritty_prompt(self, image_id: Optional[str] = None) -> str:
        """Generate a gritty mode prompt"""
        self.set_mode("gritty")
        return self.generate_prompt(image_id)
    
    def generate_from_preset(self, preset_name: str, image_id: Optional[str] = None) -> str:
        """Generate a prompt from a predefined preset"""
        presets = {
            "cinematic_grizzly": self._generate_cinematic_grizzly_bear,
            "vogue_tiger": self._generate_vogue_white_tiger,
            "candid_corso": self._generate_candid_cane_corso,
            "abstract_raven": self._generate_abstract_raven,
        }
        
        if preset_name in presets:
            return presets[preset_name](image_id)
        
        # Default to cinematic
        return self.generate_cinematic_prompt(image_id)
    
    def _generate_cinematic_grizzly_bear(self, image_id: Optional[str] = None) -> str:
        """Generate Example 1: Cinematic + Grizzly Bear"""
        self.set_mode("cinematic")
        
        # Set specific character
        self.set_character("Male", "Muscular", "High-top fade", "Deep bronze")
        
        # Set specific vehicle and mods
        self.vehicle = Vehicle("Chevrolet Chevelle SS 454 LS6", "Vintage American Muscle", 1970)
        self.paint = Paint("Solar Gold", "House of Kolor", "color")
        self.wheels = Wheel("Vossen HF-5", "Performance Street", "22-inch matte black forged monoblock")
        
        # Set location and animal
        self.location = "Abandoned warehouse"
        self.animal = Animal("Grizzly bear", ["Throne", "Street", "Warehouse"])
        self.animal_pose = "Throne"
        
        # Set jewelry
        self.jewelry_engine.metal_preference = MetalType.YELLOW_GOLD
        self.jewelry_engine.include_pendant = True
        self.jewelry_engine.include_watch = True
        
        # Set emblem
        from .logic import EmblemType, EmblemPlacement
        self.emblem_system.emblem_type = EmblemType.WATERMARK
        self.emblem_system.placement = EmblemPlacement.UPPER_RIGHT
        
        # Generate prompt
        return self.generate_prompt(image_id or "84729")
    
    def _generate_vogue_white_tiger(self, image_id: Optional[str] = None) -> str:
        """Generate Example 2: Vogue + White Tiger"""
        self.set_mode("vogue")
        
        # Set specific character
        self.set_character("Female", "Curvy", "Long braids", "Caramel")
        
        # Set specific vehicle and mods
        self.vehicle = Vehicle("Ferrari 296 GTB", "Luxury Sports Cars", 2025)
        self.paint = Paint("Chrome Mirror", "Avery Dennison", "finish")
        self.wheels = Wheel("BBS Super RS", "Performance Street", "18-inch multi-spoke mesh")
        
        # Set location and animal
        self.location = "Luxury penthouse"
        self.animal = Animal("White tiger", ["Throne", "Street", "Warehouse", "Lounge", "Runway"])
        self.animal_pose = "Lounge"
        
        # Set jewelry
        self.jewelry_engine.metal_preference = MetalType.PLATINUM
        self.jewelry_engine.include_pendant = False
        self.jewelry_engine.include_watch = False
        self.jewelry_engine.include_bracelet = True
        self.jewelry_engine.include_ring = True
        
        # Set emblem
        from .logic import EmblemType, EmblemPlacement
        self.emblem_system.emblem_type = EmblemType.GRAFFITI
        self.emblem_system.placement = EmblemPlacement.ON_WALL
        
        # Generate prompt
        return self.generate_prompt(image_id or "36158")
    
    def _generate_candid_cane_corso(self, image_id: Optional[str] = None) -> str:
        """Generate Example 3: Candid + Cane Corso"""
        self.set_mode("candid")
        
        # Set specific character
        self.set_character("Male", "Stocky", "Buzz cut", "Pale")
        
        # Set specific vehicle and mods
        self.vehicle = Vehicle("Ram 1500 TRX Final Edition", "Trucks & Vintage SUVs", 2024)
        self.paint = Paint("Matte Military Green", "3M", "finish")
        self.wheels = Wheel("Fuel Off-Road Maverick", "Heavy Duty Truck", "20x12 beadlock matte black")
        
        # Set location and animal
        self.location = "Kentucky backroad"
        self.animal = Animal("Cane Corso", ["Street", "Warehouse", "Lounge"])
        self.animal_pose = "Street"
        
        # Set jewelry
        self.jewelry_engine.metal_preference = MetalType.ROSE_GOLD
        self.jewelry_engine.include_grillz = True
        self.jewelry_engine.include_watch = True
        
        # Set emblem
        from .logic import EmblemType, EmblemPlacement
        self.emblem_system.emblem_type = EmblemType.CARVED
        self.emblem_system.placement = EmblemPlacement.ON_VEHICLE
        
        # Generate prompt
        return self.generate_prompt(image_id or "7180")
    
    def _generate_abstract_raven(self, image_id: Optional[str] = None) -> str:
        """Generate Example 4: Abstract + Raven"""
        self.set_mode("abstract")
        
        # Set specific character
        self.set_character("Androgynous", "Average", "Undercut", "Olive")
        
        # Set specific vehicle and mods
        self.vehicle = Vehicle("AC Cobra 427 S/C", "Luxury Sports Cars", 1967)
        self.paint = Paint("Holographic Flakes", "3M", "finish")
        self.wheels = Wheel("WORK Emotion CR Kiwami", "Performance Street", "18-inch stepped-lip deep concave")
        
        # Set location and animal
        self.location = "Surreal dreamscape"
        self.animal = Animal("Raven", ["Street", "Warehouse", "Lounge"])
        self.animal_pose = "Street"
        
        # Set jewelry
        self.jewelry_engine.metal_preference = MetalType.YELLOW_GOLD
        self.jewelry_engine.include_pendant = False
        self.jewelry_engine.include_watch = False
        
        # Set emblem
        from .logic import EmblemType, EmblemPlacement
        self.emblem_system.emblem_type = EmblemType.SIGIL
        self.emblem_system.placement = EmblemPlacement.FLOATING
        
        # Generate prompt
        return self.generate_prompt(image_id or "99734")


# =============================================================================
# QUICK GENERATION FUNCTIONS
# =============================================================================

def generate_cinematic_prompt(
    character: Optional[Dict[str, str]] = None,
    vehicle_category: Optional[str] = None,
    location: Optional[str] = None,
    animal: Optional[str] = None,
    image_id: Optional[str] = None
) -> str:
    """Quick function to generate a cinematic prompt"""
    generator = DWDPromptGenerator()
    generator.set_mode("cinematic")
    
    if character:
        generator.set_character(
            character.get("sex", "Male"),
            character.get("body_style", "Muscular"),
            character.get("hairstyle", "High-top fade"),
            character.get("skin_tone", "Deep bronze")
        )
    
    if vehicle_category:
        generator.vehicle = get_random_vehicle(vehicle_category)
    
    if location:
        generator.location = location
    
    if animal:
        generator.animal = next((a for a in [get_random_animal()] if a.name.lower() == animal.lower()), get_random_animal())
    
    return generator.generate_prompt(image_id)


def generate_vogue_prompt(
    character: Optional[Dict[str, str]] = None,
    luxury_vehicle: bool = True,
    location: Optional[str] = None,
    image_id: Optional[str] = None
) -> str:
    """Quick function to generate a vogue prompt"""
    generator = DWDPromptGenerator()
    generator.set_mode("vogue")
    
    if character:
        generator.set_character(
            character.get("sex", "Female"),
            character.get("body_style", "Curvy"),
            character.get("hairstyle", "Long braids"),
            character.get("skin_tone", "Caramel")
        )
    
    if luxury_vehicle:
        generator.vehicle = get_random_vehicle("Luxury Sports Cars")
    
    if location:
        generator.location = location
    
    return generator.generate_prompt(image_id)


def generate_random_prompt(mode: str = "cinematic", image_id: Optional[str] = None) -> str:
    """Generate a completely random prompt in the specified mode"""
    generator = DWDPromptGenerator()
    generator.set_mode(mode)
    generator.randomize_all()
    generator.use_random_drip = True
    generator.use_color_pop = True
    return generator.generate_prompt(image_id)
