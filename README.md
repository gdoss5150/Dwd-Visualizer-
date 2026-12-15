# DRIP for Python

Compose a photography prompt as text with the original DWD Python engine. It supports five modes, four presets, a character lock and separate vehicle, wardrobe and location catalogs. For a browser app on your phone try [DRIP Studio](https://github.com/gdoss5150/dwd-drip-visualizer6.3).

## Install from a checkout

Use a Python 3.12 virtual environment. The package has no runtime dependencies beyond Python. Building it needs setuptools and wheel.

```sh
python -m pip install .
dwd-visualizer --mode vogue --sex Female --hairstyle "Long braids" --json
dwd-visualizer --list-presets
python -m unittest discover -s tests
```

## Use as a library

```python
from dwd_visualizer import generate_prompt, generate_multiple_prompts

print(generate_prompt(mode="gritty", location="Downtown at dusk"))
takes = generate_multiple_prompts(count=3, image_id="cover", character={"hairstyle": "Buzz cut"})
print(takes[0])
```

An image ID labels a prompt. Random choices can still change. Named presets supply their own scenes and can override manual choices. Outside presets, explicit options take priority over randomization. Invalid choices can raise ValueError. This engine has a different catalog and prompt structure from the browser edition.

[Architecture](docs/ARCHITECTURE.md) · [Historical notes](docs/LEGACY.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)

## License

MIT License - Feel free to use, modify, and distribute.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
