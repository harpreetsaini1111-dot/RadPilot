from pathlib import Path

from builder_utils import build


def run():

    root = Path(__file__).resolve().parents[3]

    folders = [
        "app/measurements",
        "app/measurements/calculators",
        "app/measurements/profiles",
        "app/measurements/history",
        "app/measurements/widgets",
        "app/measurements/knowledge",
        "app/measurements/organs",
        "app/measurements/spine",
        "app/measurements/brain",
        "app/measurements/chest",
        "app/measurements/vascular",
    ]

    files = [
        "app/measurements/__init__.py",
        "app/measurements/measurement_engine.py",
        "app/measurements/measurement_session.py",
        "app/measurements/profile_manager.py",
        "app/measurements/reference_database.py",
        "app/measurements/calculator_registry.py",
        "app/measurements/report_inserter.py",
        "app/measurements/history/history_manager.py",
        "app/measurements/widgets/measurement_panel.py",
        "app/measurements/widgets/calculator_window.py",
        "app/measurements/knowledge/normal_values.py",
        "app/measurements/knowledge/interpretation_engine.py",
        "app/measurements/calculators/__init__.py",
        "app/measurements/calculators/prostate.py",
        "app/measurements/calculators/liver.py",
        "app/measurements/calculators/spleen.py",
        "app/measurements/calculators/kidney.py",
        "app/measurements/calculators/bladder.py",
        "app/measurements/calculators/thyroid.py",
        "app/measurements/calculators/testis.py",
        "app/measurements/calculators/ctr.py",
        "app/measurements/calculators/pa_aorta.py",
        "app/measurements/calculators/renal_volume.py",
        "app/measurements/calculators/liver_volume.py",
        "app/measurements/calculators/spleen_volume.py",
        "app/measurements/organs/__init__.py",
        "app/measurements/organs/liver.py",
        "app/measurements/organs/spleen.py",
        "app/measurements/organs/kidney.py",
        "app/measurements/organs/bladder.py",
        "app/measurements/organs/prostate.py",
        "app/measurements/organs/thyroid.py",
        "app/measurements/organs/testis.py",
        "app/measurements/organs/pancreas.py",
        "app/measurements/spine/__init__.py",
        "app/measurements/spine/cspine.py",
        "app/measurements/spine/dspine.py",
        "app/measurements/spine/lspine.py",
        "app/measurements/spine/canal.py",
        "app/measurements/spine/cobb.py",
        "app/measurements/spine/compression.py",
        "app/measurements/spine/cvj.py",
        "app/measurements/brain/__init__.py",
        "app/measurements/brain/evans.py",
        "app/measurements/brain/midline_shift.py",
        "app/measurements/brain/hemorrhage.py",
        "app/measurements/chest/__init__.py",
        "app/measurements/chest/ctr.py",
        "app/measurements/chest/pa_aorta.py",
        "app/measurements/chest/aorta.py",
        "app/measurements/vascular/__init__.py",
        "app/measurements/vascular/ri.py",
        "app/measurements/vascular/pi.py",
        "app/measurements/vascular/carotid.py",
        "app/measurements/profiles/cspine.json",
        "app/measurements/profiles/lspine.json",
        "app/measurements/profiles/dspine.json",
        "app/measurements/profiles/cvj.json",
        "app/measurements/profiles/prostate.json",
        "app/measurements/profiles/liver.json",
        "app/measurements/profiles/spleen.json",
        "app/measurements/profiles/kidney.json",
        "app/measurements/profiles/bladder.json",
        "app/measurements/profiles/thyroid.json",
        "app/measurements/profiles/testis.json",
        "app/measurements/profiles/ctr.json",
    ]

    build(root, folders, files)


if __name__ == "__main__":
    run()
