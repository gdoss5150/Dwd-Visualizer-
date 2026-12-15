"""
CLI Interface for DA DRIP Visualizer v4.2

Provides command-line access to the prompt generator.
"""

import argparse
import json
from .main import generate_prompt as compose
from .modes import ModeSystem, ModeType


def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="DA DRIP Visualizer v4.2 - AI Image Prompt Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate a random cinematic prompt
  python -m dwd_visualizer.cli --mode cinematic

  # Generate a vogue prompt with specific character
  python -m dwd_visualizer.cli --mode vogue --sex Female --body-style Curvy

  # Generate from preset
  python -m dwd_visualizer.cli --preset cinematic_grizzly

  # List available presets
  python -m dwd_visualizer.cli --list-presets
        """
    )
    
    # Mode selection
    parser.add_argument(
        "--mode", "-m",
        choices=["cinematic", "vogue", "candid", "abstract", "gritty"],
        default="cinematic",
        help="Generation mode (default: cinematic)"
    )
    
    # Preset selection
    parser.add_argument(
        "--preset", "-p",
        choices=["cinematic_grizzly", "vogue_tiger", "candid_corso", "abstract_raven"],
        help="Use a predefined preset"
    )
    
    # Character options
    parser.add_argument("--sex", choices=["Male", "Female", "Androgynous"], 
                        help="Character sex")
    parser.add_argument("--body-style", choices=["Athletic", "Stocky", "Slim", "Curvy", "Muscular", "Average"],
                        help="Character body style")
    parser.add_argument("--hairstyle", choices=["Buzz cut", "High-top fade", "Long braids", "Undercut", "Afro", "Bald", "Long hair", "Short hair", "Dreadlocks", "Ponytail"],
                        help="Character hairstyle")
    parser.add_argument("--skin-tone", choices=["Porcelain", "Deep bronze", "Caramel", "Olive", "Pale", "Dark", "Medium", "Fair"],
                        help="Character skin tone")
    
    # Vehicle options
    parser.add_argument("--vehicle-category", 
                        choices=["Vintage American Muscle (1960-1974)", "Modern Performance Muscle (2015-2026)", 
                                "Luxury Sports Cars", "Trucks & Vintage SUVs", "Collectible SUVs & Off-Road", 
                                "Harley-Davidson Motorcycles"],
                        help="Vehicle category")
    
    # Location options
    parser.add_argument("--location", 
                        help="Scene location (e.g., 'Abandoned warehouse', 'Luxury penthouse')")
    
    # Animal options
    parser.add_argument("--animal", 
                        choices=["Grizzly bear", "Cane Corso", "White tiger", "Albino python", "Raven", "White wolf", "Kentucky wildcats"],
                        help="Animal to include in scene")
    
    # Generation options
    parser.add_argument("--random", action="store_true", 
                        help="Generate completely random prompt")
    parser.add_argument("--image-id", 
                        help="Custom image ID for anchor tag")
    parser.add_argument("--no-color-pop", action="store_true",
                        help="Disable Color Pop Logic")
    parser.add_argument("--random-drip", action="store_true",
                        help="Enable Random Drip Mode")
    
    # Output options
    parser.add_argument("--json", action="store_true",
                        help="Output as JSON")
    parser.add_argument("--list-presets", action="store_true",
                        help="List available presets")
    parser.add_argument("--list-modes", action="store_true",
                        help="List available modes")
    parser.add_argument("--list-assets", action="store_true",
                        help="List available assets")
    
    # Count option
    parser.add_argument("--count", "-n", type=int, default=1,
                        help="Number of prompts to generate (default: 1)")
    
    args = parser.parse_args()
    if args.count < 1:
        parser.error("--count must be positive")
    return args


def list_presets():
    """List available presets"""
    presets = {
        "cinematic_grizzly": "Cinematic mode with Grizzly Bear (Example 1)",
        "vogue_tiger": "Vogue mode with White Tiger (Example 2)",
        "candid_corso": "Candid mode with Cane Corso (Example 3)",
        "abstract_raven": "Abstract mode with Raven (Example 4)",
    }
    
    print("Available Presets:")
    print("-" * 50)
    for name, description in presets.items():
        print(f"  {name:20} - {description}")
    print()


def list_modes():
    """List available modes"""
    modes = {
        "cinematic": "High-end, film-quality renders",
        "vogue": "Fashion, luxury, editorial",
        "candid": "Street, realistic, raw",
        "abstract": "Surreal, comic, next-gen",
        "gritty": "Dark, textured, urban",
    }
    
    print("Available Modes:")
    print("-" * 50)
    for name, description in modes.items():
        print(f"  {name:12} - {description}")
    print()


def list_assets():
    """List available assets"""
    from .assets import VEHICLES, STREETWEAR, ANIMALS, LOCATIONS
    
    print("Available Assets:")
    print("=" * 50)
    
    print("\nVEHICLES:")
    for category, vehicles in VEHICLES.items():
        print(f"  {category}:")
        for v in vehicles[:3]:  # Show first 3
            print(f"    - {v}")
        if len(vehicles) > 3:
            print(f"    ... and {len(vehicles) - 3} more")
    
    print("\nSTREETWEAR:")
    for category, items in STREETWEAR.items():
        print(f"  {category}:")
        for item in items[:3]:
            print(f"    - {item}")
        if len(items) > 3:
            print(f"    ... and {len(items) - 3} more")
    
    print("\nANIMALS:")
    for animal in ANIMALS.values():
        print(f"  - {animal.name} (Poses: {', '.join(animal.valid_poses)})")
    
    print("\nLOCATIONS:")
    for location in LOCATIONS[:10]:
        print(f"  - {location}")
    if len(LOCATIONS) > 10:
        print(f"  ... and {len(LOCATIONS) - 10} more")
    print()


def generate_prompt(args) -> str:
    fields = ("sex", "body_style", "hairstyle", "skin_tone")
    character = {k: getattr(args, k) for k in fields if getattr(args, k)}
    return compose(mode=args.mode, character=character, vehicle_category=args.vehicle_category,
                   location=args.location, animal=args.animal, preset=args.preset,
                   image_id=args.image_id, use_color_pop=not args.no_color_pop,
                   use_random_drip=args.random_drip or args.random, randomize=args.random)


def main():
    """Main CLI entry point"""
    args = parse_args()
    
    # Handle list commands
    if args.list_presets:
        list_presets()
        return
    
    if args.list_modes:
        list_modes()
        return
    
    if args.list_assets:
        list_assets()
        return
    
    # Generate prompts
    prompts = []
    for i in range(args.count):
        prompt = generate_prompt(args)
        prompts.append(prompt)
    
    # Output
    if args.json:
        output = {
            "count": len(prompts),
            "mode": args.preset.split("_")[0] if args.preset else args.mode,
            "prompts": prompts
        }
        print(json.dumps(output, indent=2))
    else:
        for i, prompt in enumerate(prompts, 1):
            if args.count > 1:
                print(f"\n{'='*60}")
                print(f"PROMPT {i} of {args.count}")
                print(f"{'='*60}")
            print(prompt)
            if i < len(prompts):
                print()


if __name__ == "__main__":
    main()
