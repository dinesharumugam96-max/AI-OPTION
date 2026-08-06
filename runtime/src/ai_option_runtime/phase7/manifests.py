"""Exact manifest repositories for datasets, models, replay, simulation, and experiments."""

from __future__ import annotations

from runtime.configuration.loader import ConfigLoader
from runtime.schemas.phase7 import DatasetManifest, ExperimentManifest, ReplayManifest, SimulationPolicy


class ManifestError(ValueError):
    pass


class Phase7ManifestRepository:
    def __init__(self, *, loader: ConfigLoader | None = None) -> None:
        self.loader = loader or ConfigLoader()
        settings = self.loader.load("mock")
        self._datasets = self._parse(settings.registries.datasets, "datasets", DatasetManifest, "dataset_id")
        self._replays = self._parse(settings.registries.replays, "replays", ReplayManifest, "replay_id")
        self._simulations = self._parse(settings.registries.simulations, "policies", SimulationPolicy, "policy_id")
        self._experiments = self._parse(settings.registries.experiments, "experiments", ExperimentManifest, "experiment_id")
        models = self.loader.load_registry(settings.registries.models).get("model_manifests", [])
        self._models = {(str(item.get("manifest_id")), str(item.get("version"))): dict(item) for item in models if isinstance(item, dict)}

    def _parse(self, path, collection: str, model, id_field: str):
        raw = self.loader.load_registry(path)
        parsed = [model.model_validate(item) for item in raw.get(collection, [])]
        indexed = {(getattr(item, id_field), item.version): item for item in parsed}
        if len(indexed) != len(parsed):
            raise ManifestError(f"duplicate {collection} identity")
        return indexed

    @staticmethod
    def _resolve(index, identity: str, version: str, kind: str):
        try:
            return index[(identity, version)]
        except KeyError as error:
            raise ManifestError(f"unknown {kind}: {identity}@{version}") from error

    def dataset(self, identity: str, version: str = "1.0.0") -> DatasetManifest:
        return self._resolve(self._datasets, identity, version, "dataset")

    def replay(self, identity: str, version: str = "1.0.0") -> ReplayManifest:
        return self._resolve(self._replays, identity, version, "replay manifest")

    def simulation(self, identity: str, version: str = "1.0.0") -> SimulationPolicy:
        return self._resolve(self._simulations, identity, version, "simulation policy")

    def experiment(self, identity: str, version: str = "1.0.0") -> ExperimentManifest:
        return self._resolve(self._experiments, identity, version, "experiment")

    def model(self, identity: str, version: str = "1.0.0") -> dict:
        return dict(self._resolve(self._models, identity, version, "model manifest"))
