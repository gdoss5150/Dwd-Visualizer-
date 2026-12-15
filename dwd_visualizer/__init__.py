"""
DA DRIP Visualizer v4.2
Official Prompt Generator for Dough Pour Down Productions

A mobile app mega-prompt generator that constructs text-only mega-prompts
for AI image generation (MidJourney, Stable Diffusion, etc.).

Combines 8-layer prompt architecture with DWD-specific logic systems to
produce cinematic, vogue, candid, or abstract prompts with character
consistency, color pop, jewelry layering, animal assets, and emblem placement.
"""

from .assets import (
    VEHICLES, PAINTS, WHEELS, STREETWEAR, ANIMALS, LOCATIONS,
    get_random_vehicle, get_random_paint, get_random_wheels,
    get_random_streetwear, get_random_animal, get_random_location
)
from .logic import (
    CharacterLock, RandomDripMode, ColorPopLogic, DWDEmblemSystem,
    JewelryLayeringEngine, AnimalAssetsLogic, LockLogic, StepBackLogic,
    CleanCanvasLogic
)
from .modes import ModeSystem, MODES
from .generator import DWDPromptGenerator
from .brand import DWD_BRAND_GUIDELINES

__version__ = "4.2.0"
__author__ = "Dough Pour Down Productions"

# Main exports
__all__ = [
    # Assets
    'VEHICLES', 'PAINTS', 'WHEELS', 'STREETWEAR', 'ANIMALS', 'LOCATIONS',
    'get_random_vehicle', 'get_random_paint', 'get_random_wheels',
    'get_random_streetwear', 'get_random_animal', 'get_random_location',
    
    # Logic Systems
    'CharacterLock', 'RandomDripMode', 'ColorPopLogic', 'DWDEmblemSystem',
    'JewelryLayeringEngine', 'AnimalAssetsLogic', 'LockLogic', 
    'StepBackLogic', 'CleanCanvasLogic',
    
    # Modes
    'ModeSystem', 'MODES',
    
    # Generator
    'DWDPromptGenerator',
    
    # Brand
    'DWD_BRAND_GUIDELINES',
    
    # Version
    '__version__', '__author__'
]

from .main import generate_prompt, generate_multiple_prompts

__all__ += ["generate_prompt", "generate_multiple_prompts"]
