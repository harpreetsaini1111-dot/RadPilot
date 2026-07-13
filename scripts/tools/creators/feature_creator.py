from creators.creator_base import CreatorBase
from creators.feature_templates import FEATURE_FILES, SUBFOLDERS


class FeatureCreator(CreatorBase):

    def create(self, feature):

        name = feature.lower()

        module = self.root / "app" / "modules" / name

        self.create_folder(module)

        for folder in SUBFOLDERS:

            self.create_folder(module / folder)

            self.create_file(module / folder / "__init__.py")

        for item in FEATURE_FILES:

            filename = item.format(name=name)

            self.create_file(module / filename)

        print()

        print("=" * 50)

        print(f"Feature '{feature}' created successfully.")

        print("=" * 50)
