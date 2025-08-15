"""Defines hello component."""

from typing import Annotated

from pxc.experimental.base.decorator import component
from pxd.experimental.kubeflow.pickle import PickleObject
from pydantic import BaseModel, Field


class HelloWorldConfig(BaseModel):
    """Kedro config for Hello parameters."""

    name: str = Field(default="World")


@component
def hello_world(config: HelloWorldConfig) -> Annotated[str, PickleObject(name="string")]:
    message = f"Hello {config.name}!"

    print(message)
    return message
