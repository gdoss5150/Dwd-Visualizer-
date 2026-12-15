> Historical reference. See the current README for installation, supported behavior and known limits.

# DA DRIP Visualizer v4.2

**Official Prompt Generator for Dough Pour Down Productions**

*A Mobile App Mega-Prompt Generator | Text-Only Output | No Video/Rendering*

## 🎯 Overview

**DA DRIP Visualizer v4.2** is a **mobile app prompt generator** that constructs **text-only mega-prompts** for AI image generation (MidJourney, Stable Diffusion, etc.). It combines **8-layer prompt architecture** with **DWD-specific logic systems** to produce **cinematic, vogue, candid, or abstract** prompts with **character consistency, color pop, jewelry layering, animal assets, and emblem placement**.

**Key Principle:** *Text-only output. No video generation. No rendering. Pure prompt assembly.*

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/gdoss5150/Dwd-Visualizer-.git
cd Dwd-Visualizer-

# Install the package
pip install -e .

# Or install from PyPI (when available)
pip install dwd-visualizer
```

## 🚀 Quick Start

### Using the CLI

```bash
# Generate a random cinematic prompt
python -m dwd_visualizer.cli --mode cinematic

# Generate a vogue prompt with specific character
python -m dwd_visualizer.cli --mode vogue --sex Female --body-style Curvy

# Generate from preset (Example 1: Cinematic + Grizzly Bear)
python -m dwd_visualizer.cli --preset cinematic_grizzly

# Generate 5 random prompts
python -m dwd_visualizer.cli --random --count 5

# List available presets
python -m dwd_visualizer.cli --list-presets

# List available modes
python -m dwd_visualizer.cli --list-modes

# List available assets
python -m dwd_visualizer.cli --list-assets
```

### Using the Python API

```python
from dwd_visualizer import generate_prompt, DWDPromptGenerator

# Simple generation
prompt = generate_prompt(mode="cinematic")
print(prompt)

# With specific parameters
prompt = generate_prompt(
    mode="vogue",
    character={
        "sex": "Female",
        "body_style": "Curvy",
        "hairstyle": "Long braids",
        "skin_tone": "Caramel"
    },
    vehicle_category="Luxury Sports Cars",
    location="Luxury penthouse",
    animal="White tiger"
)
print(prompt)

# Using the generator class
generator = DWDPromptGenerator()
generator.set_mode("cinematic")
generator.set_character("Male", "Muscular", "High-top fade", "Deep bronze")
prompt = generator.generate_prompt("84729")
print(prompt)

# Generate from preset
prompt = generator.generate_from_preset("cinematic_grizzly")
print(prompt)
```

## 🏷️ Anchor System

Every prompt **MUST** start with an anchor tag in brackets. The anchor identifies the mode/style and ensures AI reads the prompt correctly.

| Mode | Anchor Format | Example | Use Case |
|------|---------------|---------|----------|
| **Cinematic** | `[CINEMATIC_imgXXXX]` | `[CINEMATIC_img84729]` | High-end, film-quality renders |
| **Vogue** | `[VOGUE_EDITORIALimgXXXX]` | `[VOGUE_EDITORIALimg667]` | Fashion, luxury, editorial |
| **Candid** | `[HEIC_IMG_XXXX]` | `[HEIC_IMG_7180]` | Street, realistic, raw |
| **Gritty** | `[Warnerbro_IMG_XXXX]` | `[Warnerbro_IMG_55421]` | Dark, textured, urban |
| **Abstract/Superhero** | `[Marvel_IMG_XXXX]` | `[Marvel_IMG_99734]` | Surreal, comic, next-gen |

**⚠️ RULE:** Anchor **ALWAYS** appears first, on its own line or at the start of the prompt. No comma after the anchor for Vogue mode. Comma optional for others.

## 🎬 Mode System

### Hard-Locked Settings (Mandatory)

| Mode | Camera | Lens | Lighting | Time of Day | Aspect Ratio |
|------|--------|------|----------|-------------|--------------|
| **Cinematic** | ARRI Alexa 65 | 24mm Prime | Golden Hour | Sunset/Twilight | 16:9 |
| **Vogue** | Hasselblad H6D | 80mm Macro | Soft Studio | Controlled | 4:5 |
| **Candid** | iPhone 15 Pro Max | 35mm f/1.4 Prime | Natural Daylight | Daytime | 9:16 |
| **Abstract** | Quantum/Abstract Lens | Varies | Surreal | Any | 1:1 |
| **Gritty** | ARRI Alexa Mini LF | 18mm Ultra Wide | Low Key | Night | 16:9 |

**⚠️ RULE:** These settings are **non-negotiable** per mode. All other layers (subject, drip, assets, etc.) are **optional**.

## 📦 Asset Databases

The system includes comprehensive databases for:

- **Vehicles**: 50+ vehicles across 6 categories (Vintage Muscle, Modern Muscle, Luxury Sports, Trucks, SUVs, Motorcycles)
- **Paints & Wraps**: House of Kolor, PPG, BASF, Dodge, Ferrari, Lamborghini colors + various finishes
- **Wheels & Rims**: Performance Street and Heavy Duty Truck wheels
- **Streetwear**: Tops, Bottoms, Footwear, Jewelry from top brands
- **Animals**: 7 animals with valid poses and contexts
- **Locations**: 15+ scene locations

## 🧠 Logic Systems

### 1. Character Lock
Maintains consistent character appearance across multiple prompts with:
- Sex (Male/Female/Androgynous)
- Body Style (Athletic, Stocky, Slim, Curvy, etc.)
- Hairstyle (Buzz cut, High-top fade, Long braids, Undercut, etc.)
- Skin Tone (Porcelain, Deep bronze, Caramel, Olive, etc.)

### 2. Random Drip Mode
Randomizes clothing, jewelry, and shoes while **preserving Character Lock**.

### 3. Color Pop Logic™
Auto-suggests **contrasting colors** between clothes and vehicle:
- Dark clothes → Bright/metallic vehicle colors (Solar Gold, Chrome Mirror, etc.)
- Light clothes → Deep/dark vehicle colors (Matte Black, Plum Crazy, etc.)
- Colorful clothes → Monochrome or complementary vehicle colors

### 4. DWD Emblem System
Places the **DWD emblem** (D with dollar-sign lines) in the scene with 7 types and multiple placements.

### 5. Jewelry Layering Engine
Smartly pairs and layers jewelry for **realistic, non-clipping** results:
- Max **3 chains** at once (Cuban + Franco + Rope)
- Pendants **must** match chain metal (gold/silver/platinum)
- Watches **must** complement other jewelry (no clashing metals)
- Grillz **only** with streetwear/casual fits

### 6. Animal Assets Logic
Places animals in scenes with **realistic poses and interactions**.

### 7. Lock Logic
Freezes specific elements across multiple prompts:
- Face (expression, features)
- Pose (standing, leaning, sitting, etc.)
- Chain (jewelry remains identical)
- Vehicle (same car, same angle)
- Gender (Character Lock)
- Pet/Prop (animal or object stays)

### 8. Step-Back Logic™
Ensures **full-body, full-vehicle, full-environment** shots with proper framing:
- **Tight**: 0-5ft - Detail shots (jewelry, face, etc.)
- **Medium**: 5-15ft - Half-body, partial vehicle
- **Wide**: 15-25ft - Full subject + vehicle
- **Environmental**: 25-50ft - Full scene (subject + vehicle + background)

### 9. Clean Canvas Logic™
Ensures **no visual clutter, no distractions, no unrealistic elements**.

## 📄 Example Prompts

### Example 1: Cinematic + Grizzly Bear
```
[CINEMATIC_img84729]
A hyper-detailed muscular male with a high-top fade and deep bronze skin tone, wearing a Supreme box-logo heavyweight pullover hoodie in matte black with red accent stitching, classic khaki Dickies 874 work pants with reinforced stitching, and Air Jordan 1 Retro High OG 'Bred' sneakers. He drips in a 30-inch 14k yellow gold Cuban link chain with a diamond-encrusted Jesus piece pendant, and a 40mm iced-out Rolex Day-Date President in 18k yellow gold with diamond bezel. Standing confidently beside a 1970 Chevrolet Chevelle SS 454 LS6 with House of Kolor Solar Gold metallic paint, black racing stripes, cowl induction hood, and Vossen HF-5 22-inch matte black forged monoblock wheels. A majestic grizzly bear sits enthroned on a rusted car hood to his left. Shot on ARRI Alexa 65 with 24mm Prime, Golden Hour lighting. DWD emblem (gold 'D' with dollar-sign lines) subtly watermarked in the upper right corner. STEP-BACK™ 25ft  FRAMING: Wide environmental shot, camera positioned 30-50 feet back to capture full subject, vehicle, and warehouse background with neon DWD graffiti. Critical realism, true-to-brand materials, authentic textures, 8k resolution, photorealistic, masterpiece, highly detailed. Exclude: no extra fingers, no warped hands, no melted face, no plastic skin, no fake text, no duplicate limbs, no oversmoothing, no cartoon style, no blurry eyes, no deformed anatomy, no watermark, no logo. 16:9
```

### Example 2: Vogue + White Tiger
```
[VOGUE_EDITORIALimg36158]
A stunning curvy female with long braided hair and caramel skin tone, posing in a tailored Gucci premium athletic tracksuit jacket with GG monogram pattern and velvet collar, matching Gucci tracksuit pants with elastic cuffs, and Balenciaga Triple S chunky sneakers in black. She wears a thick solid platinum Chino link chain (24") with high-polish finish, a Cartier Love bracelet in 18k yellow gold, and a Bulgari Serpenti viper ring in 18k rose gold with pavé diamonds. Leaning against a 2025 Ferrari 296 GTB wrapped in Avery Dennison Chrome Mirror finish with BBS Super RS 18-inch multi-spoke mesh wheels. A white tiger lounges elegantly across the Ferrari's hood, its fur glowing under the soft light. Luxury penthouse background with marble floors, floor-to-ceiling windows showing a city skyline at dusk, and a DWD fire sigil graffitied on the wall in electric blue and gold. Shot on Hasselblad H6D with 80mm macro lens, Soft Studio lighting. STEP-BACK™ 15ft  FRAMING: Full-body fashion shot, camera positioned 10-20 feet back to capture subject, vehicle, and penthouse background. Ultra-luxury, Vogue magazine aesthetic, hyper-detailed fabrics, jewel sparkles, automotive reflections, ultra-sharp focus, creamy bokeh. Exclude: no extra fingers, no warped hands, no melted face, no plastic skin, no fake text, no duplicate limbs, no oversmoothing, no cartoon style, no blurry eyes, no deformed anatomy, no watermark, no logo. 4:5
```

## 🎨 DWD Brand Guidelines

### Colors (Hex Codes):
- **Purple**: #6A0DAD
- **Gold**: #FFD700
- **Black**: #0A0A0A
- **Neon Pink**: #FF206E
- **Electric Blue**: #00F5FF

### Branding:
- **DWD Logo**: Stylized 'D' with dollar-sign lines
- **Tagline**: "Dough Pour Down Productions"
- **Vibe**: Outlaw, Southern, Luxury, Street

## 📱 Mobile App UI Guidelines

### Easy Mode:
- **Presets**: One-click randomize (Random Drip)
- **Quick Select**: Mode, Character Lock, Vehicle Class
- **Auto-Apply**: Color Pop Logic, DWD Emblem (watermark)

### Pro Mode:
- **Full Customization**: All asset databases accessible
- **Jewelry Layering Engine**: Smart metal matching
- **Animal Assets**: 7 animals × 20+ poses
- **DWD Emblem System**: 7 emblem types × multiple placements
- **Advanced FX**: Step-Back Logic, Clean Canvas Logic

### UI Design:
- **Colors**: DWD palette (Purple, Gold, Black, Neon Pink, Electric Blue)
- **Accents**: Animated logo, gradient buttons, gold/chrome highlights
- **Layout**: Sleek, novice-friendly but pro-powerful

## 🔧 Technical Notes

### Firebase/JSON Schema (Backend)
- **Modes**: Cinematic, Vogue, Candid, Abstract, Gritty
- **Character Lock**: sex, body_style, hairstyle, skin_tone
- **DWD Emblem**: type, placement, color
- **Jewelry**: categories, metal_types, layering_limits
- **Animals**: species, poses, contexts
- **Locations**: types, lighting_presets
- **Color Pop Logic**: clothing_colors, vehicle_colors, contrast_rules
- **Lock Logic**: locked_elements (face, pose, chain, vehicle, gender, pet)

**Note:** Firebase may be sunsetted. Consider **Supabase** or **self-hosted JSON** as alternatives.

## 💡 Pro Tips

1. **Start with the anchor** – AI reads it first (nano-banana optimized)
2. **Layer assets logically** – Character → Drip → Jewelry → Vehicle → Animal → Location
3. **Use Color Pop Logic™** – Auto-contrast clothes vs. vehicle for max impact
4. **Lock what matters** – Use Lock Logic for consistent elements across prompts
5. **Step-Back™ always** – Ensures full scene capture
6. **DWD Emblem everywhere** – Watermark, decal, or graffiti in every prompt
7. **Negative prompts mandatory** – Prevents AI deformities

## ✅ Final Checklist

Before generating any prompt, verify:
- [ ] Anchor is first and properly formatted
- [ ] Mode-specific camera/lighting is hard-locked
- [ ] Character Lock is applied (if needed)
- [ ] Color Pop Logic is used (clothes vs. vehicle contrast)
- [ ] DWD Emblem is placed
- [ ] Jewelry is properly layered (no clipping)
- [ ] Animal is in a valid pose/context
- [ ] STEP-BACK™ and FRAMING are included
- [ ] Negative prompts are at the end
- [ ] Aspect ratio matches the mode

## 📚 API Documentation

### Main Classes

#### `DWDPromptGenerator`
The main prompt generator class that combines all systems.

**Methods:**
- `set_mode(mode: str)` - Set generation mode
- `set_character(sex: str, body_style: str, hairstyle: str, skin_tone: str)` - Set character
- `randomize_all()` - Randomize all components
- `generate_prompt(image_id: str = None) -> str` - Generate complete prompt
- `generate_cinematic_prompt(image_id: str = None) -> str` - Generate cinematic prompt
- `generate_vogue_prompt(image_id: str = None) -> str` - Generate vogue prompt
- `generate_candid_prompt(image_id: str = None) -> str` - Generate candid prompt
- `generate_abstract_prompt(image_id: str = None) -> str` - Generate abstract prompt
- `generate_gritty_prompt(image_id: str = None) -> str` - Generate gritty prompt
- `generate_from_preset(preset_name: str, image_id: str = None) -> str` - Generate from preset

#### `ModeSystem`
Manages mode-specific settings.

**Methods:**
- `set_mode(mode: ModeType)` - Set current mode
- `get_anchor(image_id: str = None) -> str` - Get anchor tag
- `get_shot_description() -> str` - Get shot description
- `get_quality_specs() -> str` - Get quality specifications
- `get_aspect_ratio() -> str` - Get aspect ratio

#### `CharacterLock`
Maintains consistent character appearance.

**Methods:**
- `get_description() -> str` - Get character description
- `get_hyper_detailed_description() -> str` - Get detailed description
- `to_dict() -> dict` - Serialize to dictionary
- `from_dict(data: dict) -> CharacterLock` - Create from dictionary

### Logic Systems

#### `ColorPopLogic`
Auto-contrast colors between clothes and vehicle.

**Static Methods:**
- `get_contrasting_paint(clothing_color: str) -> Paint` - Get contrasting paint
- `get_vehicle_paint_for_outfit(top: StreetwearItem, bottom: StreetwearItem) -> Paint` - Get paint for outfit

#### `DWDEmblemSystem`
Manages DWD emblem placement.

**Methods:**
- `get_emblem_description() -> str` - Get emblem description
- `create_random() -> DWDEmblemSystem` - Create random emblem config

#### `JewelryLayeringEngine`
Generates properly layered jewelry sets.

**Methods:**
- `generate_layered_jewelry() -> List[JewelryItem]` - Generate jewelry set
- `get_jewelry_description(jewelry: List[JewelryItem]) -> str` - Get description

#### `AnimalAssetsLogic`
Manages animal poses and actions.

**Static Methods:**
- `get_valid_poses(animal_name: str) -> List[str]` - Get valid poses
- `get_animal_action(animal: Animal, pose: str, location: str = "") -> str` - Get action description

#### `LockLogic`
Manages locked elements.

**Methods:**
- `add_lock(element: LockableElement)` - Add element to lock
- `remove_lock(element: LockableElement)` - Remove element from lock
- `is_locked(element: LockableElement) -> bool` - Check if element is locked
- `get_lock_description() -> str` - Get lock description

#### `StepBackLogic`
Manages shot framing.

**Methods:**
- `get_step_back_description(mode: str = "cinematic") -> str` - Get step-back description
- `for_mode(mode: str) -> StepBackLogic` - Create for specific mode

#### `CleanCanvasLogic`
Ensures clean prompts.

**Static Methods:**
- `get_negative_prompt() -> str` - Get standard negative prompt
- `get_quality_assurance_prompt() -> str` - Get QA additions
- `validate_prompt(prompt: str) -> List[str]` - Validate prompt

## 🎯 Quality Specs (Recommended)

### Resolution & Detail:
- `8K UHD` / `ultra-realistic 8K` / `hyper-detailed`
- `photorealistic` / `masterpiece` / `highly detailed`
- `true-to-brand materials` / `authentic textures`

### Lighting Enhancements:
- `volumetric lighting` / `HDR` / `cinematic color grading`
- `VFX-grade realism` / `studio grade polish`

### Film Effects:
- `35mm Kodak Portra 400 film grain` (for candid/gritty)
- `anamorphic lens flares` (for cinematic)
- `chromatic aberration` / `sensor noise` (for realism)

## 📌 Quick Reference Cheat Sheet

| Element | Cinematic | Vogue | Candid | Abstract | Gritty |
|---------|-----------|-------|--------|----------|--------|
| **Anchor** | `[CINEMATIC_imgXXXX]` | `[VOGUE_EDITORIALimgXXXX]` | `[HEIC_IMG_XXXX]` | `[Marvel_IMG_XXXX]` | `[Warnerbro_IMG_XXXX]` |
| **Camera** | ARRI Alexa 65 + 24mm | Hasselblad H6D + 80mm | iPhone 15 Pro Max + 35mm | Quantum/Abstract | ARRI Alexa Mini LF + 18mm |
| **Lighting** | Golden Hour | Soft Studio | Natural Daylight | Surreal | Low Key |
| **Aspect** | 16:9 | 4:5 | 9:16 | 1:1 | 16:9 |
| **STEP-BACK™** | 20-30ft | 10-20ft | 10-25ft | 0-10ft | 15-25ft |
| **Style** | Critical realism | Ultra-luxury | Gritty realism | Hyper-stylized | Dark realism |

## 🔥 DWD PROMPT GENERATOR v4.2 – READY TO RENDER

*"When it's time to drop the prompt, drop the prompt."* – Gabe D.

*"You are a master ghostwriter for Dirty South trap rap... Output full song + separate style prompt box for Suno."* – DWD Lore

## 📄 License

MIT License - Feel free to use, modify, and distribute.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
