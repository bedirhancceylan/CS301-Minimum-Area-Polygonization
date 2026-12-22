from pathlib import Path

# Support the repository layout and the packaged course submission layout.
SOURCE_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = (SOURCE_ROOT.parent if SOURCE_ROOT.name == "Source_Codes" else SOURCE_ROOT) / "Experiment_Results"
