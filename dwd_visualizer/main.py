"""
Main entry point for DA DRIP Visualizer v4.2

This module provides the main API for generating DWD prompts.
"""

from .generator import (
    DWDPromptGenerator, 
    generate_cinematic_prompt, 
    generate_vogue_prompt,
    generate_random_prompt
)
from .modes import ModeSystem, ModeType, MODES
from .logic import (
    CharacterLock, Sex, BodyStyle, Hairstyle, SkinTone,
    RandomDripMode, ColorPopLogic, DWDEmblemSystem,
    JewelryLayeringEngine, MetalType, AnimalAssetsLogic,
    LockLogic, LockableElement, StepBackLogic, CleanCanvasLogic
)
from .assets import (
    VEHICLES, PAINTS, WHEELS, STREETWEAR, ANIMALS, LOCATIONS,
    get_random_vehicle, get_random_paint, get_random_wheels,
    get_random_streetwear, get_random_animal, get_random_location
)
from .brand import DWD_BRAND_GUIDELINES, DWDColors, DWDLogo

__all__ = [
    # Main Generator
    'DWDPromptGenerator',
    'generate_cinematic_prompt',
    'generate_vogue_prompt',
    'generate_random_prompt',
    
    # Modes
    'ModeSystem', 'ModeType', 'MODES',
    
    # Logic Systems
    'CharacterLock', 'Sex', 'BodyStyle', 'Hairstyle', 'SkinTone',
    'RandomDripMode', 'ColorPopLogic', 'DWDEmblemSystem',
    'JewelryLayeringEngine', 'MetalType', 'AnimalAssetsLogic',
    'LockLogic', 'LockableElement', 'StepBackLogic', 'CleanCanvasLogic',
    
    # Assets
    'VEHICLES', 'PAINTS', 'WHEELS', 'STREETWEAR', 'ANIMALS', 'LOCATIONS',
    'get_random_vehicle', 'get_random_paint', 'get_random_wheels',
    'get_random_streetwear', 'get_random_animal', 'get_random_location',
    
    # Brand
    'DWD_BRAND_GUIDELINES', 'DWDColors', 'DWDLogo',
]


def generate_prompt(
    mode: str = "cinematic",
    character: dict = None,
    vehicle_category: str = None,
    location: str = None,
    animal: str = None,
    use_color_pop: bool = True,
    use_random_drip: bool = False,
    image_id: str = None,
    preset: str = None,
    randomize: bool = False,
) -> str:
    """
    Generate a DWD prompt with the specified parameters.
    
    Args:
        mode: Generation mode ('cinematic', 'vogue', 'candid', 'abstract', 'gritty')
        character: Character parameters (sex, body_style, hairstyle, skin_tone)
        vehicle_category: Vehicle category from assets
        location: Scene location
        animal: Animal to include
        use_color_pop: Enable Color Pop Logic
        use_random_drip: Enable Random Drip Mode
        image_id: Custom image ID for anchor tag
        preset: Use a predefined preset
        randomize: Shuffle before applying explicit selections
    
    Returns:
        Generated prompt string
    
    Example:
        >>> prompt = generate_prompt(
        ...     mode="cinematic",
        ...     character={"sex": "Male", "body_style": "Muscular", 
        ...                "hairstyle": "High-top fade", "skin_tone": "Deep bronze"},
        ...     vehicle_category="Vintage American Muscle (1960-1974)",
        ...     location="Abandoned warehouse",
        ...     animal="Grizzly bear"
        ... )
    """
    if mode.lower() not in {m.value for m in ModeType}:
        raise ValueError("Unknown mode")
    if vehicle_category and vehicle_category not in VEHICLES:
        raise ValueError("Unknown vehicle category")
    if preset and preset not in {"cinematic_grizzly", "vogue_tiger", "candid_corso", "abstract_raven"}:
        raise ValueError("Unknown preset")
    generator = DWDPromptGenerator()
    generator.set_mode(mode.lower())
    if randomize:
        generator.randomize_all()
    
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
        generator.animal = next((a for a in ANIMALS.values() if a.name.casefold() == animal.casefold()), None)
        if generator.animal is None:
            raise ValueError("Unknown animal")
        valid_poses = generator.animal.valid_poses
        generator.animal_pose = valid_poses[0] if valid_poses else "Street"
    
    generator.use_color_pop = use_color_pop
    generator.use_random_drip = use_random_drip
    
    if preset:
        return generator.generate_from_preset(preset, image_id)
    
    return generator.generate_prompt(image_id)


def generate_multiple_prompts(
    count: int = 5,
    mode: str = "cinematic",
    **kwargs
) -> list:
    """
    Generate multiple prompts.
    
    Args:
        count: Number of prompts to generate
        mode: Generation mode
        **kwargs: Additional arguments passed to generate_prompt
    
    Returns:
        List of generated prompts
    """
    if type(count) is not int or count < 1:
        raise ValueError("Count must be a positive integer")
    base_id = kwargs.get("image_id")
    prompts = []
    for i in range(count):
        if base_id:
            kwargs["image_id"] = f"{base_id}_{i+1}"
        prompts.append(generate_prompt(mode=mode, **kwargs))
    return prompts


# Example usage
if __name__ == "__main__":
    print("DA DRIP Visualizer v4.2 - Example Usage")
    print("=" * 60)
    
    # Example 1: Simple cinematic prompt
    print("\n1. Simple Cinematic Prompt:")
    print("-" * 40)
    prompt = generate_prompt(mode="cinematic")
    print(prompt[:200] + "..." if len(prompt) > 200 else prompt)
    
    # Example 2: Vogue prompt with specific character
    print("\n2. Vogue Prompt with Specific Character:")
    print("-" * 40)
    prompt = generate_prompt(
        mode="vogue",
        character={
            "sex": "Female",
            "body_style": "Curvy",
            "hairstyle": "Long braids",
            "skin_tone": "Caramel"
        }
    )
    print(prompt[:200] + "..." if len(prompt) > 200 else prompt)
    
    # Example 3: From preset
    print("\n3. From Preset (Cinematic + Grizzly Bear):")
    print("-" * 40)
    prompt = generate_prompt(preset="cinematic_grizzly")
    print(prompt[:200] + "..." if len(prompt) > 200 else prompt)
    
    # Example 4: Multiple prompts
    print("\n4. Multiple Random Prompts:")
    print("-" * 40)
    prompts = generate_multiple_prompts(count=3, mode="random")
    for i, p in enumerate(prompts, 1):
        print(f"Prompt {i}: {p[:100]}...")
    
    print("\n" + "=" * 60)
    print("For more examples, use the CLI:")
    print("  python -m dwd_visualizer.cli --help")
