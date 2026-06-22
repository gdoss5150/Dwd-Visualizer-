"""
Mode System for DA DRIP Visualizer v4.2

Implements the mode system with hard-locked settings for each mode.
"""

import random
from typing import Dict, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum


class ModeType(Enum):
    CINEMATIC = "cinematic"
    VOGUE = "vogue"
    CANDID = "candid"
    ABSTRACT = "abstract"
    GRITTY = "gritty"


@dataclass
class ModeSettings:
    """Hard-locked settings for a specific mode"""
    mode_type: ModeType
    camera: str
    lens: str
    lighting: str
    time_of_day: str
    aspect_ratio: str
    style: str
    step_back_range: Tuple[int, int]  # (min, max) in feet
    
    def get_camera_description(self) -> str:
        """Get the camera and lens description"""
        return f"{self.camera} with {self.lens}"
    
    def get_lighting_description(self) -> str:
        """Get the lighting description"""
        parts = [self.lighting]
        if self.time_of_day and self.time_of_day != "Any":
            parts.append(self.time_of_day)
        return ", ".join(parts)


# Hard-Locked Settings (Mandatory)
MODES: Dict[ModeType, ModeSettings] = {
    ModeType.CINEMATIC: ModeSettings(
        mode_type=ModeType.CINEMATIC,
        camera="ARRI Alexa 65",
        lens="24mm Prime",
        lighting="Golden Hour",
        time_of_day="Sunset/Twilight",
        aspect_ratio="16:9",
        style="Critical realism",
        step_back_range=(20, 30)
    ),
    ModeType.VOGUE: ModeSettings(
        mode_type=ModeType.VOGUE,
        camera="Hasselblad H6D",
        lens="80mm Macro",
        lighting="Soft Studio",
        time_of_day="Controlled",
        aspect_ratio="4:5",
        style="Ultra-luxury",
        step_back_range=(10, 20)
    ),
    ModeType.CANDID: ModeSettings(
        mode_type=ModeType.CANDID,
        camera="iPhone 15 Pro Max",
        lens="35mm f/1.4 Prime",
        lighting="Natural Daylight",
        time_of_day="Daytime",
        aspect_ratio="9:16",
        style="Gritty realism",
        step_back_range=(10, 25)
    ),
    ModeType.ABSTRACT: ModeSettings(
        mode_type=ModeType.ABSTRACT,
        camera="Quantum/Abstract Lens",
        lens="Varies",
        lighting="Surreal",
        time_of_day="Any",
        aspect_ratio="1:1",
        style="Hyper-stylized",
        step_back_range=(0, 10)
    ),
    ModeType.GRITTY: ModeSettings(
        mode_type=ModeType.GRITTY,
        camera="ARRI Alexa Mini LF",
        lens="18mm Ultra Wide",
        lighting="Low Key",
        time_of_day="Night",
        aspect_ratio="16:9",
        style="Dark realism",
        step_back_range=(15, 25)
    ),
}


@dataclass
class ModeSystem:
    """
    Manages the mode system with hard-locked settings.
    
    These settings are NON-NEGOTIABLE per mode:
    - Cinematic: ARRI Alexa 65 + 24mm Prime + Golden Hour + Sunset/Twilight
    - Vogue: Hasselblad H6D + 80mm Macro + Soft Studio + Controlled
    - Candid: iPhone 15 Pro Max + 35mm f/1.4 Prime + Natural Daylight + Daytime
    - Abstract: Quantum/Abstract Lens + Varies + Surreal + Any
    """
    current_mode: ModeType = ModeType.CINEMATIC
    
    def get_settings(self) -> ModeSettings:
        """Get the current mode's settings"""
        return MODES[self.current_mode]
    
    def set_mode(self, mode: ModeType) -> None:
        """Set the current mode"""
        self.current_mode = mode
    
    def get_anchor(self, image_id: Optional[str] = None) -> str:
        """Generate the anchor tag for the current mode"""
        if not image_id:
            image_id = f"img{random.randint(1000, 99999)}"
        
        anchors = {
            ModeType.CINEMATIC: f"[CINEMATIC_{image_id}]",
            ModeType.VOGUE: f"[VOGUE_EDITORIAL{image_id}]",
            ModeType.CANDID: f"[HEIC_IMG_{image_id}]",
            ModeType.ABSTRACT: f"[Marvel_IMG_{image_id}]",
            ModeType.GRITTY: f"[Warnerbro_IMG_{image_id}]",
        }
        
        return anchors.get(self.current_mode, f"[{self.current_mode.value.upper()}_{image_id}]")
    
    def get_shot_description(self) -> str:
        """Generate the shot description for the current mode"""
        settings = self.get_settings()
        return f"Shot on {settings.get_camera_description()}, {settings.get_lighting_description()} lighting"
    
    def get_quality_specs(self) -> str:
        """Get quality specifications for the current mode"""
        settings = self.get_settings()
        
        quality_specs = {
            ModeType.CINEMATIC: "Critical realism, true-to-brand materials, authentic textures, 8k resolution, photorealistic, masterpiece, highly detailed",
            ModeType.VOGUE: "Ultra-luxury, Vogue magazine aesthetic, hyper-detailed fabrics, jewel sparkles, automotive reflections, ultra-sharp focus, creamy bokeh",
            ModeType.CANDID: "Gritty, unfiltered realism, natural skin textures, film grain, authentic street vibes",
            ModeType.ABSTRACT: "Hyper-stylized, otherworldly, mind-bending, next-gen universe ready",
            ModeType.GRITTY: "Dark, textured, urban, film noir, high contrast, gritty details",
        }
        
        return quality_specs.get(self.current_mode, "High quality, detailed, realistic")
    
    def get_aspect_ratio(self) -> str:
        """Get the aspect ratio for the current mode"""
        return self.get_settings().aspect_ratio
    
    @classmethod
    def from_string(cls, mode_string: str) -> 'ModeSystem':
        """Create ModeSystem from string mode name"""
        mode_map = {
            "cinematic": ModeType.CINEMATIC,
            "vogue": ModeType.VOGUE,
            "candid": ModeType.CANDID,
            "abstract": ModeType.ABSTRACT,
            "gritty": ModeType.GRITTY,
        }
        mode = mode_map.get(mode_string.lower(), ModeType.CINEMATIC)
        return cls(current_mode=mode)
