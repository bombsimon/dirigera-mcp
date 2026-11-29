from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator
from pydantic.alias_generators import to_camel

from .client.models.device_attributes_patch import DeviceAttributesPatch
from .client.models.device_patch import DevicePatch

Percent = Annotated[int, Field(ge=0, le=100)]


class DeviceChanges(BaseModel):
    """What to change. Leave out everything that should stay as it is."""

    # The group routes accept anything, so bad values must be stopped here.
    model_config = ConfigDict(extra="forbid")

    is_on: bool | None = None
    light_level: int | None = Field(
        None, ge=1, le=100, description="Brightness percent. Turn off with is_on."
    )
    color_temperature: int | None = Field(None, gt=0, description="Kelvin.")
    color_hue: float | None = Field(
        None, ge=0, le=360, description="Degrees, sent together with color_saturation."
    )
    color_saturation: float | None = Field(None, ge=0, le=1)
    blinds_target_level: Percent | None = Field(None, description="Percent closed.")
    blinds_state: Literal["stopped", "up", "down"] | None = None
    fan_mode: Literal["auto", "low", "medium", "high", "on", "off"] | None = None
    volume: Percent | None = None
    child_lock: bool | None = None
    status_light: bool | None = None

    @model_validator(mode="after")
    def _check_combination(self) -> Self:
        if not self.attributes():
            raise ValueError("Give at least one change")

        if (self.color_hue is None) != (self.color_saturation is None):
            raise ValueError("Give color_hue and color_saturation together")

        if self.color_hue is not None and self.color_temperature is not None:
            raise ValueError("Give either a color or a color_temperature, not both")

        return self

    def attributes(self) -> dict[str, bool | int | float | str]:
        values = self.model_dump(exclude_none=True)

        return {to_camel(name): value for name, value in values.items()}

    def to_patch(self, transition_milliseconds: int | None) -> DevicePatch:
        patch = DevicePatch(
            attributes=DeviceAttributesPatch.from_dict(self.attributes())
        )

        if transition_milliseconds is not None:
            patch.transition_time = transition_milliseconds

        return patch
