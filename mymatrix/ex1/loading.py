import importlib
import importlib.metadata
import sys

packages = [("pandas", "Data manipulation ready"),
            ("numpy", "Numerical computation ready"),
            ("matplotlib", "Visualization ready")]
loaded = {}
missing = []
for name, description in packages:
    try:
        loaded[name] = importlib.import_module(name)
    except ImportError:
        missing.append(name)


def compare_tools() -> None:
    print("Dependency management comparison:")
    print("Installed versions:")
    for name, _ in packages:
        print(f"  {name}: {importlib.metadata.version(name)}")
    print()
    print("Tool   | File             | Virtual env | Versions locked")
    print("pip    | requirements.txt | manual      | no")
    print("Poetry | pyproject.toml   | automatic   | yes (poetry.lock)")
    print()
    if "pypoetry" in sys.prefix:
        print("Currently running with: Poetry")
    else:
        print("Currently running with: pip")


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")
    print()
    if missing:
        print("The following packages are not installed:")
        for package in missing:
            print(package)
        print("Please follow the instructions")
        print("Install with pip:")
        print(" pip install -r requirements.txt")
        print()
        print("Install with Poetry:")
        print(" poetry install")
    else:
        print("Checking dependencies:")
        for name, description in packages:
            if name in loaded:
                version = loaded[name].__version__
                print(f"[OK] {name} ({version}) - {description}")
        print()
        print("Analyzing Matrix data...")
        data = loaded["numpy"].random.randn(1000)
        dframe = loaded["pandas"].DataFrame({"value": data})
        print(f"Processing {len(dframe)} data points...")
        pl = importlib.import_module("matplotlib.pyplot")
        pl.plot(dframe["value"])
        print("Generating visualization...")
        pl.savefig("matrix_analysis.png")
        print()
        print("Analysis complete!")
        print("Results saved to: matrix_analysis.png")
        compare_tools()
